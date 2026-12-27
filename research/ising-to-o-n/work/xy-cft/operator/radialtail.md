# 空环两侧的逆密度及短闭链的检验

**伸缩不动场上的推导，待复核。** 固定三维临界自由 XY 的一个伸缩不动磁聚点。以下只用[真球上的径向热步](../oddgain/fixed.md#有限带在真球上的矩)、[热迹 (1)](../copy/purity.md#结论)及非真空能量下界 $\Delta>1/2$。对两份磁记录，若第一份在一只球内，另一份在同心扩大 $e^t$ 倍的球外，$t>0$，记各自边缘之积为 $\mu$，联合律为 $\nu$。允许每边独立的私有处理，大小和精度不限。置 $t_0=\min(1,t)$。则
$$
 \boxed{\begin{aligned}
         k&=d\nu/d\mu,\qquad
                      \log\int k^2\,d\mu\le C t_0^{-2},\\
         \mu\{k<e^{-u}\}
                  &\le C\exp(-c\,t_0^{4/5} u^{2/5})
                             \qquad (u>0).
 \end{aligned}}                                                     \tag{1}
$$
因而任意正比例空档都有双向绝对连续性。第二式是条件积方向的**对数**尾，并未给负次幂可积。

## 正向位移的耗散

将内外两球的半径各换回一。设单位球面芽的概率为 $\pi$，径向半群 $P_r=e^{-rD}$ 有对称非负核 $K_r$，由 Hilbert–Schmidt 性
$$
     \int K_r^2\,d(\pi\otimes\pi)=\operatorname{Tr} P_{2r}
                                           \le\exp(C(1+r^{-2})) .
$$
给定两球上相应的芽，内外记录可以分别按单侧条件核独立补出，见[球面分隔](../clock/proxy.md#在指定开盒中取得任意有限带)。于是 $\mu$ 与 $\nu$ 由同一读法分别作用于 $\pi\otimes\pi$ 和 $K_t\,d(\pi\otimes\pi)$。第一式由条件 Jensen。对任意记录事件，记 $0\le f\le1$ 为这份读法给出的球面对上的条件概率。记
$$
             p(r)=\int f K_r\,d(\pi\otimes\pi),\qquad
             b=\int f\,d(\pi\otimes\pi).
$$

取 $0<a<r$。用[双向耗散 (6)](../interior/entropy.md#双向的耗散)的证明，正向导数可以保留系数 $1/2$。具体为
$$
         (r-a)p'(r)
          \le \tfrac12 p(r)\big(\log\operatorname{Tr}P_{2a}
                                                 +3\log(1/p(r))\big).
                                                                    \tag{2}
$$
在 $p=0$ 取连续值。下面给出计算。

算子只作用在 $\pi\otimes\pi$ 的第二坐标，$u=K_a$，$v=f$。先以 $L=(P_h-1)/h$，$h>0$，代替生成元 $-D$，写 $T=r-a$、$U_s=e^{sL}u$、$V_s=e^{(T-s)L}v$，$p_h=\langle U_s,V_s\rangle$。令 $\mathsf M$ 为平稳起点和一次 $P_h$ 转移终点的联合分布，此分布对称。以 $A_i,B_i$ 表在两端读出的 $U_s,V_s$，$i=0,1$。置 $d(x,y)=x\log(x/y)-x+y$。有
$$
 \begin{aligned}
 p_h'&=\frac1{2h}\int(A_1-A_0)(B_0-B_1)\,d\mathsf M,\\
 \mathcal E_s&=\frac1h\int\big[B_0d(A_1,A_0)+A_0d(B_1,B_0)\big]d\mathsf M .
 \end{aligned}
$$
因
$$
 \begin{aligned}
   \sum_{i=0,1}\big[B_i d(A_{1-i},A_i)+A_i d(B_{1-i},B_i)\big]
        &=(A_1B_0-A_0B_1)\log\frac{A_1B_0}{A_0B_1}
                            -2(A_1-A_0)(B_0-B_1)\\
        &\ge 2(A_1-A_0)(B_0-B_1),
 \end{aligned}
$$
利用对称性得 $p'_h\le\mathcal E_s/2$。末行用
$(x-y)\log(x/y)\ge4(\sqrt x-\sqrt y)^2$，以及
$(\sqrt{A_1B_0}-\sqrt{A_0B_1})^2-(A_1-A_0)(B_0-B_1)
                       =(\sqrt{A_1 B_1}-\sqrt{A_0 B_0})^2$。

由两份对数熵的导数，
$$
 \int_0^T\mathcal E_s\,ds
   =\left[\int U_s V_s(\log V_s-\log U_s)
                                  \,d(\pi\otimes\pi)\right]_0^T
       \le p_h\left(\log\|u\|_2^2+3\log(1/p_h)\right).
$$
确实终点含 $\log v$ 的一项非正，起点的 $u V_0\log u$ 积分由 Jensen 至多 $p_h\log(\|u\|_2^2/p_h)$。其余两份减项各至少 $p_h\log p_h$，分别以 $u$ 及 $v$ 为权使用凸性。可先将 $u$ 截在正紧区间并重新归一，$v$ 从下方取正底保持 $\le1$。得到 $T p_h'$ 的上盖后再用二阶极限去截断。最后送 $h\downarrow0$，$e^{TL}$ 与 $L e^{TL}$ 的谱乘子分别逐点收敛到 $e^{-T\lambda}$ 和 $-\lambda e^{-T\lambda}$，且均一致有界，故得 (2)。

## 到独立律的代价

设 $b>0$。由热迹及谱隙，
$$
                  |p(r)-b|\le\|K_r-1\|_2\le C e^{-r/2}
                                                   \qquad(r\ge1).
$$
取 $L_b=1+\log(1/b)$，在 $R=C_1 L_b\ge2$ 有 $p(R)\ge b/2$。置 $X(r)=\log(1/p(r))$。由 (2) 用 $a=1/2$，
$$
                 X'(r)\ge-\frac{3 X(r)+C}{2(r-1/2)}
                                   \qquad (1\le r\le R).
$$
在 $p>0$ 的连通段积分，因 $X$ 有有限上界，该段可延至一。于是 $X(1)\le C L_b^{5/2}$，$r\ge1$ 的同一上盖也成立。

在 $0<r\le1$，(2) 是各点只取一次导数的不等式，故可各取 $a=r/8$，得
$$
              X'(r)+\frac{12}{7r}X(r)\ge-C r^{-3}.
$$
同样积分，得任意 $t>0$ 有
$$
       \log(1/p(t))\le
                 C\left(t_0^{-2}+t_0^{-12/7} L_b^{5/2}\right)
                                     \le C t_0^{-2}L_b^{5/2}.      \tag{3}
$$
将事件取为 $k<e^{-u}$，此时 $p(t)\le b e^{-u}$，由 (3) 即得 (1)。

## 递归锥的空档条件

在[短闭链的检验 (1)](../rayleigh/atomic.md#单步和整段的假设)中，令 $z$ 是候选，$E$ 是固定叶，$J$ 是当前项中的活动块。若 $z$ 的全部磁窗支撑能放入一球，$E\cup J$ 的全部磁窗支撑在它的同心扩大 $e^t$ 倍球外，可取参考 $Q_z=q_z$，即该候选的无条件边缘。于是
$$
      q_{E\cup J}\{R_{J,z}(\cdot,u)>1/(2a_5)\}
                         \le C a_5 \exp(-c\, t_0^{4/5} u^{2/5}).
                                                                    \tag{4}
$$
原文的 $R_{J,z}$ 就是对 $q_z$ 积分的密度下尾指示，故 (4) 是 (1) 后再用 Markov。若 $t_0^{-1}=N^{o(1)}$，该处 $\delta(\epsilon)$ 可取 $\epsilon/3$。两组只要能经共同共形换图落在这份几何也一样。尤其不要求 $E$ 有界。

还有一个局部版本。只要有 $E_0\subset E$，使上述两组支撑可改为 $z\cup E_0$ 与 $J\cup(E\setminus E_0)$，则取 $Q_z=q(dx_z\mid x_{E_0})$ 后有以下带前因子的版本。这里 $E_0$ 必须可以对一次取锥中的所有项共用。事实上以 $\mu'$ 记两组边缘之积、$k'$ 记实际密度，令 $L=E\cup J$，$k_L=E_{\mu'}[k'\mid x_L]$。实际 $L$ 边缘乘参考核就是 $k_L\,d\mu'$，实际补读核相对参考的密度是 $k'/k_L$。因此其下尾至多
$$
 \begin{aligned}
 \int \mathbf1_{\{k'<e^{-u}k_L\}} k_L\,d\mu'
     &\le e^{-u/2}\|k_L\|_2^2+
                \|k_L\|_2\mu'\{k'<e^{-u/2}\}^{1/2}.
 \end{aligned}
$$
这里若直接用 (1) 第一行，代入 $t_0\downarrow0$ 时会有额外 $e^{C t_0^{-2}}$。所以 (4) 原形用于这一版本时取 $t_0$ 有共同正下界。$t_0^{-1}=N^{o(1)}$、$u=N^\epsilon$ 时仍可用上述同一 $\delta(\epsilon)$。

这项检验要求有能把整组装入的空环。没有把任意贴近候选的固定叶当作可删条件，也未在一般三维分块上验证递归锥的所有步骤。
