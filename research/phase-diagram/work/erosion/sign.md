# 将普通温差换成奇重项的衰减

研究推导，待复核。三维假设温带对每键很小的独立反号混合有一个耐受性。这里是把两种边权**先平均**再取 Gibbs 律。所得模型仍满足余弦的 Ginibre 不等式。微分估计还是[正偶重边不贯通](parity.md)的一项补充，能在多数输运所需的奇重边上控制两份流哪一份取奇重的偏差。

## 有限图比较

有限图，零场，允许加鬼点。用边权
$$
       W_{J,\eta}(c)=\cosh(Jc)+\eta\sinh(Jc)
        =\frac{1+\eta}2 e^{Jc}+\frac{1-\eta}2 e^{-Jc},
      \qquad c=\cos(\nabla_e\theta),\quad J>0,\quad 0<\eta\le1 .
$$
各边可以取不同参数。写 $G(p)=\langle\cos(p\cdot\theta)\rangle$。那么各 $G(p)$ 和任一对整数荷余弦的协方差非负。逐边有
$$
  \boxed{\quad
       0\le \eta_e\partial_{\eta_e} G(p)
            \le e^{2\sqrt2 J_e} J_e\partial_{J_e}G(p).
    \quad}                                                          \tag{1}
$$
从而对 $J_e\le J_*$，$C=e^{2\sqrt2 J_*}$，
$$
          G_{J\eta^C,1}(p)\ \le\ G_{J,\eta}(p)\ \le\ G_{J,1}(p).
                                                                        \tag{2}
$$
左边的边强为 $J_e\eta_e^C$。逐边沿 $J_e(s)=J_e\eta_e^C e^{Cs}$，$\eta_e(s)=e^{-s}$，从 $s=0$ 积到 $-\log\eta_e$ 即可。

### 双角核

以下的核序 $\succeq$ 指正半定核序，两个自变量分别是双角 $\alpha,\delta$ 在同一键上的差。令 $x,y$ 为两差的余弦，$a,b$ 为两差的正弦，物理两份余弦为 $c_1=xy+ab,c_2=xy-ab$。置 $w_\pm=(1\pm\eta)/2$。同一键两份的权
$$
 K=W(c_1)W(c_2)=w_+^2 e^{2Jxy}+w_-^2 e^{-2Jxy}
                             +2w_+w_-\cosh(2Jab)
$$
全由两边同函数相乘、系数非负的项组成。普通 Ginibre 证明逐键相乘，再对两层相同的正弦插入取平方，即得协方差非负。单个余弦的非负性来自 $W$ 自身的非负 Fourier 系数。

对 $t=J,\eta$，用反对称的导数核
$$
       D_t=(\partial_t W(c_1)) W(c_2)-W(c_1)(\partial_t W(c_2)).
$$
对全图除本边外使用 $K$，本边用 $D_t$，两角各插入 $\sin(p\cdot\alpha),\sin(p\cdot\delta)$，所得积分为 $Z^2\partial_t G(p)$。直接算得
$$
 \begin{aligned}
 D_\eta&=\sinh(2Jab)\succeq0,\\
 D_J&=2ab\big(w_+^2 e^{2Jxy}-w_-^2e^{-2Jxy}\big)
                +4w_+w_- xy\sinh(2Jab)
       \succeq2\eta ab\cosh(2Jxy).
 \end{aligned}
$$
最后一行只保留第一括号中的偶次幂。

### 两种幂级数的比较

取有限组角上的任一实线性泛函 $L$。令
$$
          z_j=\frac{(2J)^j}{\sqrt{(2j)!}}L(ax^{2j}) .
$$
则 $D_\eta$ 在 $L$ 上的二次型为
$$
  2J\sum_{k\ge0}\left|
   \sum_{j=0}^k(-1)^j (2J)^{k-j}\binom kj
                    \sqrt{\frac{(2j)!}{(2k+1)!}}z_j
       \right|^2 .
$$
这是用 $a^{2k+1}=a(1-x^2)^k$。由 $2i(2i-1)\ge2i^2$，
$$
       \binom kj\sqrt{\frac{(2j)!}{(2k+1)!}}
               \le \frac{2^{-(k-j)/2}}{(k-j)!}.
$$
因此上面的二次型至多 $2Je^{2\sqrt2J}\sum_j |z_j|^2$，只需对卷积取 $\ell^1$ 范数。右侧平方和正是 $ab\cosh(2Jxy)$ 的二次型。故 $\eta D_\eta\preceq Je^{2\sqrt2 J}D_J$，给出 (1)。核展开绝对一致收敛，正半定性也可直接从有限点集传到积分。

## 普通双流上的含义

在 $\eta=1$ 取大耦合图自己两份独立有向流，第一份净流出量 $p$，第二份无源。把每条边的全部箭头编号，记总重数为 $k_e$。如[单位流公式](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，条件于 $k$ 的两列定向 $\sigma,\tau$ 独立均匀，净流出量都为 $p$。同号箭头属于第一份，异号箭头属于第二份。记
$$
    b_e(k)=\mathbb E\left[\prod_{i=1}^{k_e}\sigma_{e,i}\ \middle|\ k\right],
           \qquad j_e(k)=\mathbb E\left[\sum_{i=1}^{k_e}\sigma_{e,i}
                                                       \ \middle|\ k\right].
$$
第一份与第二份在边 $e$ 上取奇重的条件概率之差正好是 $\mathbf1_{k_e\ \mathrm{odd}} b_e(k)^2$。这是因为第二份重数的奇偶号为 $\prod_i\sigma_{e,i}\tau_{e,i}$。而 $\eta_e$ 给物理单份 Taylor 权中的奇重项乘 $\eta_e$，所以在 $G(p)>0$ 时，
$$
  \boxed{\quad
    \mathbb E_p\mathbf1_{k_e\ \mathrm{odd}} b_e(k)^2
       =\left.\partial_{\eta_e}\log G(p)\right|_{\eta=1}
       \le e^{2\sqrt2 J_e}\,\mathbb E_p\frac{j_e(k)^2}{k_e}.
       \quad}                                                       \tag{3}
$$
零重时右边按零计。这里控制的是一整条键的奇偶号，允许多支平行箭头。

## 任意小的奇重衰减和独立删边

取两份相同边强 $J$ 的流，第一份用普通模型，第二份用 $W_{J,\eta}$。第二份的每张 Taylor 表额外乘 $\prod_{e:k_e^{(2)}\ \mathrm{odd}}\eta_e$。两份均无源，记 $E$ 为总重数正的边集。在 $E$ 上逐边独立，以概率 $\delta_e=(1-\eta_e)/(1+\eta_e)$ 删除整条边。对 $p=x-y$，
$$
   \boxed{\qquad
     \Pr(x\longleftrightarrow y)
            \ge\frac{G_{J,1}(p)^2G_{J,\eta}(p)^2}{G_{J,1}(2p)} .
   \qquad}                                                         \tag{4}
$$
与[温差记录法](reveal.md#亲和度)类似，但本次只观察每条键的方向乘积。给定总表 $k$，对每列方向置 $\xi_e(\sigma)=\prod_i\sigma_{e,i}$。两列符号的额外权为
$$
          \prod_e\left[\eta_e+(1-\eta_e)
                        \mathbf1_{\xi_e(\sigma)=\xi_e(\tau)}\right].
$$
选取第二项时记录 $e$ 和其共同符号，余下部分按两列目标分别计数。与所引公式 (1) 一样，目标 $u,v$ 两律的亲和度为
$$
        \frac{G_{J,1}((u+v)/2)G_{J,\eta}((u-v)/2)}
                    {\sqrt{G_{J,1}(u)G_{J,1}(v)}} .
$$
在两支撑交集上取 $u=0,v=2p$，两列相减的一半是整数流，散度为 $-p$。在有记号的边，这条整数流必为偶数，因为两列方向乘积相同。因而没有记号的正重边中必有从 $x$ 到 $y$ 的路。对交集用 Cauchy 后保留 $u=0$ 的概率。给定总表和其它边是否做记号，当前边做记号的条件赔率至少 $(1-\eta_e)/(2\eta_e)$，只须按共同符号的两个取值用平方和不等式，与逐支记录时相同。逐边耦合得到 (4)。

在三维若 $\beta_\chi<t<\beta_c$，取 $\eta<1$ 足够接近一，使 $t\eta^C>\beta_\chi$。由 (2)、(4)，[两温度删边后的平均簇大小无穷](reveal.md#假设温带中的后果)同样适用于普通 $t$ 流与衰减奇重项的 $t$ 流之并，删边率为 $(1-\eta)/(1+\eta)$。全格取有限盒的任一局部极限即可，固定有限边集的重数一致紧由配分中仅放大这些边的耦合得到。此结论允许整键删边率与 $1-\eta$ 同阶，没有使用单份流支撑随参数的随机序。
