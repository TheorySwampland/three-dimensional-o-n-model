# 两个出口在齐向角处的显式预测与严格余量

考虑[双出口删除](port-circle.md)中的任意有限铁磁 XY 图，保留侧为 $D$，删除侧为 $S$，跨边在 $S$ 内只接至固定的 $s,t$。允许两侧内部任意非负耦合。从 $D$ 取非负源 $W=\sum_{i\in D}w_i z_i$。点积归一，$z_i=e^{\mathrm i\theta_i}$，各点先验为归一圆周 Haar。给定 $z_s=1,z_t=z$ 后，记
$$
             m(z)=\mathbb E(W\mid 1,z),\qquad
             \Delta(z)=m(z)^2-\mathbb E(W^2\mid 1,z).
$$
两者只依赖 $D$ 与跨边。令 $m_{\rm c}=\mathbb E(W\mid S)$，
$\Delta_{\rm c}=m_{\rm c}^2-\mathbb E(W^2\mid S)$，故分别等于
$z_s m(z_t/z_s),z_s^2\Delta(z_t/z_s)$。

## 结论

令
$$
 h_t=\left.\frac1{\mathrm i}\frac{d}{d\theta}m(e^{\mathrm i\theta})
                         \right|_{\theta=0},\qquad h_s=m(1)-h_t.
$$
则 $h_s,h_t\ge0$。这两个数与 $S$ 内部的边无关，而且
$$
 \boxed{\begin{aligned}
 \mathbb E|m_{\rm c}-h_s z_s-h_t z_t|^2
       &\le \tfrac{19}{20}\mathbb E\operatorname{Re}
                      (\bar z_s\bar z_t\Delta_{\rm c}),\\
 \mathbb E|W-h_s z_s-h_t z_t|^2
       &\le\mathbb E_D |W|^2-\tfrac1{20}\mathbb E|\Delta_{\rm c}|.
 \end{aligned}}                                                        \tag{1}
$$
这里 $\mathbb E_D$ 指仅保留 $D$ 的自由期望。齐向时 $D$ 所见沿实轴的场为 $b_i=J_{is}+J_{it}$，
$Y_i=\operatorname{Im} z_i$，则
$$
 h_v=\sum_{i\in D}J_{iv}\langle Y_i\operatorname{Im}W\rangle_{D,b},
                         \qquad v=s,t .                               \tag{2}
$$
这由转动第 $v$ 个角、再同时转动两个角即得。给定绝对值，$Y$ 符号服从零场铁磁 Ising，因而 (2) 非负。

[条件方差界 (2)](port-circle.md#归结为角度上的线性预测)给出
$\mathbb E|W-m_{\rm c}|^2+\mathbb E|\Delta_{\rm c}|
 \le\mathbb E_D|W|^2$。故只须证明第一行。下面直接对齐向角的一阶插值估计，无须先找到最优预测。

## 两种有理函数

采用[二元行列式 (4)–(5)](port-circle.md#一个两变量行列式)的逼近，变量改为 $z=1/r$。暂省去逼近下标。写 $x=\operatorname{Re}z$，角权重为
$$
 L(x)=c\prod_{j=1}^n D_j(x),\qquad
 D_j(x)=1+2a_j x+a_j^2,\quad 0<a_j<1 .
$$
每对倒数根贡献一因子，按重数列出。令
$$
 A_j=\frac z{z+a_j}=\frac{1+a_j z}{D_j},\qquad
 B_j=\frac z{1+a_j z}=\frac{a_j+z}{D_j}.
$$
由该行列式公式，存在实对称半正定矩阵 $H$，指标 $i$ 对应的 $\psi_i$ 为 $1,z$ 或 $A_j,B_j$，每个 $j$ 恰有这两种后者各一次，使
$$
        m=\sum_i H_{ii}\psi_i,\qquad
        \Delta=\sum_{i,k}H_{ik}^2\psi_i\psi_k .                        \tag{3}
$$
即把 $1/(r+1/a_j)=a_j A_j$ 的正系数吸收到矩阵的行列中。分别记 $A_j,B_j$ 的对角系数为 $u_j,v_j$。以下圆周积分均用归一 Haar，权重 $L$ 不必归一。对线性泛函 $I(g)=\int g(z)L(x)$，置
$$
 H_j=I\left(\frac{(1+a_j^2)x+2a_j}{D_j^2}\right).
$$
$H_j$ 同时为 $I(\operatorname{Re}(\bar z A_j^2))$ 和
$I(\operatorname{Re}(\bar z B_j^2))$。展开 (3) 后有
$$
        I(\operatorname{Re}(\bar z\Delta))
            \ge\sum_j(u_j^2+v_j^2)H_j.                               \tag{4}
$$
确实，在非对角项中两个分母可从 $L$ 中各消掉一枚相应的线性因子。若同属一对，则 $\bar z A_j B_j=1/D_j$。若来自不同的对，剩余 Laurent 多项式的系数非负。含 $1,z$ 的项也同样非负。

写 $L'/L=Q=\sum_j 2a_j/D_j$，导数对 $x$ 而取。圆周分部积分
$\int x g(x)=\int(1-x^2)g'(x)$ 用在 $g=L/D_j$ 后得到
$$
              H_j=I\big((1-x^2)Q/D_j\big).                            \tag{5}
$$
此处因 $(1+a_j^2)x+2a_j=xD_j+2a_j(1-x^2)$，$D_j^{-1}$ 的导数项恰好抵消。

## 齐向插值的误差

$(A_j\pm B_j)/\sqrt2=(1\pm a_j)(1\pm z)/(\sqrt2 D_j)$。将其中的 $D_j$ 换成 $(1+a_j)^2$，得到的就是在 $z=1$ 匹配值和角导数的一次式。$1+z$ 与 $1-z$ 作为平面向量正交。因此对
$c_j^\pm=(u_j\pm v_j)/\sqrt2$，插值残差的平方是以下两项之和，
$$
   (1\pm x)(1-x)^2\left(\sum_j c_j^\pm
                 \frac{1\pm a_j}{(1+a_j)^2}\frac{2a_j}{D_j}\right)^2.
$$
以 $2a_j/D_j$ 为权用 Cauchy–Schwarz，括号平方至多为
$$
     Q\sum_j (c_j^\pm)^2\frac{(1\pm a_j)^2}{(1+a_j)^4}
                                           \frac{2a_j}{D_j}.
$$
以下对两项分别积分。

令 $a=a_j,D=D_j$。按测度 $(1-x^2)L Q/D$ 归一，与按 $(1-x^2)/D$ 归一相比较，前者相对后者的密度比正比于 $L'=LQ$，关于 $x$ 单调不减。因此任意非负递减函数在前者下的均值不大于在后者下的均值。正号项取函数 $1-x$，负号项取 $(1-x)^2/(1+x)$。于是积分后 $H_j(c_j^\pm)^2$ 的系数至多为
$$
    b_\pm(a)=\frac{2a(1\pm a)^2}{(1+a)^4}
      \frac{\int (1\pm x)(1-x)^2/D}{\int (1-x^2)/D}.
$$

按 $\int z^k/D=(-a)^{|k|}/(1-a^2)$，分母为 $1/2$，正负号的分子依次为
$(2+a)/4$ 和 $(10+5a+a^2)/(4(1-a))$。故
$$
  b_+(a)=\frac{a(2+a)}{(1+a)^2}\le\frac34,\qquad
  b_-(a)=\frac{a(1-a)(10+5a+a^2)}{(1+a)^4}<\frac{19}{20}.
$$
后一式乘清分母后的差为 $19-124a+214a^2+156a^3+39a^4$，前三项因判别式为负而严格正。

合并两项并用 $(c_j^+)^2+(c_j^-)^2=u_j^2+v_j^2$，由 (4) 得 (1) 第一行在有限逼近时成立。若无非零极点，则一次式已经精确。逼近同时在单位圆的一固定闭环带上一致收敛，因为原来各边指数的逼近在该处及有界源上一致收敛。故相关角导数在 $1$ 处也收敛，零源配分在单位圆上严格正，归一化后即得 (1)。

本页结论对任意温度和强度成立。把 $S$ 的角固定为两组常值时，$D$ 内的角依赖仍是同一个二元行列式问题。多个独立出口各自取角时，(5) 中的同一个非负角密度及其导数未必能继续使用。
