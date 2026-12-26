# 整表观测后的局部指数矩

**研究推导，待复核。** 取三维自由 XY 的一个非高斯共形磁场子列，$1/2<\Delta<3/4$，$q=2\Delta$，$\beta=3-q$。实际用的是[多尺度磁重叠](hierarchy.md)的单级输入和球反射配对，不需要有限谱带。以下证明对[局部盒](path.md)给定**全表**后的结论。关键在于对条件 Hermite 系数取 Hilbert 范数后再做普通一阶平均。

## 结论

$X$ 是任意有限磁窗表。每窗的直径、上确界及每单位球触及的窗数一致有界。允许两色、变号及删去坐标。给定 $0<t\le1$，记 $R=t^{-1/\beta}$，$D$ 是任意半径至多 $C R$ 的球中一批坐标。给各坐标独立高斯噪声，读
$$
                 Y_i=\sqrt{u_i} X_i+Z_i,\qquad 0\le u_i\le t .
$$
对每个固定 $a>0$，
$$
   \boxed{\quad
     \mathbb E\exp\!\big(
       a t\|\mathbb E[X_D X_D^\top\mid Y]\|_{\rm HS}\big)
                                      \le C_a .
          \quad}                                                   \tag{1}
$$
常数与表长、$D,t$ 及各 $u_i$ 无关。因而 $t\|\operatorname{Cov}(X_D\mid Y)\|_{\rm HS}$、$t\|\mathbb E[X_D\mid Y]\|^2$ 均有此界。这里没有主方向固定或从本盒中选取的限制。第二矩矩阵的迹一般没有此界。

还可在给定 $Y$ 后，用新噪声读 $\sqrt{at}\,X_D+Z'$。若 $f$ 是这个条件律相对标准高斯 $\gamma$ 的密度，则
$$
                       \mathbb E\|f\|_{L^p(\gamma)}^p
                                             \le C_{p,a}
                           \qquad(1\le p<\infty).                 \tag{2}
$$

## 观测和补充读数的交换

先取任意有限维信号，其平方范数有一切指数矩。对每列 $s_i\ge0$，令
$$
      \varphi_s(X)=\left(
             \prod_i \frac{(\sqrt{s_i}X_i)^{k_i}}{\sqrt{k_i!}}
                           \right)_{k\in\mathbb N_0^n},
      \qquad M=\mathbb E[\varphi_s(X)\mid Y].
$$
记 $X,X'$ 在下式的内层期望中为给定 $Y$ 的条件独立副本，
$$
   g(s,Y)=\|M\|^2
     =\mathbb E\!\left[\exp\!\left(\sum_i s_i X_i X_i'\right)
                                                              \mid Y\right],
   \qquad H(s;u)=\mathbb E\sqrt{g(s,Y)}.
$$
$g$ 就是补充报告的条件密度的高斯二阶矩。积分高斯并用 Tonelli 即得，级数表示按平方指数矩绝对收敛。$g\ge1$。$H$ 在 $s$ 中逐项不减，取对数后凸。前一项看非负系数，后一项两次用 Hölder。作为 $u$ 的函数也逐项不减，因为低精度报告可以由高精度报告再加噪声取得，条件期望取范数后用 Jensen。

对 $0\le v_i\le u_i$ 同时有
$$
                   \boxed{\qquad
                   H(s;u)\le H(s+v;u-v) .
                          \qquad}                                  \tag{3}
$$
把读数拆成精度 $u-v$ 的 $W$ 和独立噪声下精度 $v$ 的额外读数。两者的高斯正交组合给精度 $u$ 的原读数加纯噪声。令
$$
      L_v(z,X)=\exp\!\left(\sum_i\sqrt{v_i}z_i X_i
                                        -\frac12\sum_i v_i X_i^2\right).
$$
条件归一化常数与外层密度恰好消去，于是
$$
\begin{aligned}
   H(s;u)
     &=\mathbb E_W\int
           \|\mathbb E[\varphi_s(X)L_v(z,X)\mid W]\|\,d\gamma(z)\\
     &\le\mathbb E_W\left(\int
           \|\mathbb E[\varphi_s(X)L_v(z,X)\mid W]\|^2
                                                \,d\gamma(z)\right)^{1/2}\\
     &=H(s+v;u-v).
\end{aligned}
$$
最后一步用给定 $W$ 的两份独立信号积分，$\int L_v(z,X)L_v(z,X')\,d\gamma(z)=\exp(\sum_i v_i X_i X_i')$。

若 $H(at\mathbf1_D;u)$ 对每个固定 $a$ 有共同界，便蕴含 (1)、(2)。事实上，$Z=X_D^\top X_D'$ 的各阶条件矩非负，且
$$
    \mathbb E[Z^{2k}\mid Y]
             \ge \mathbb E[Z^2\mid Y]^k
             =\|\mathbb E[X_D X_D^\top\mid Y]\|_{\rm HS}^{2k}.
$$
从而 $g(at\mathbf1_D,Y)$ 至少为相应的双曲余弦。在 $2a$ 用 $H$ 的界得到 (1)。对 (2)，取整数 $m\ge\max(p,2)$。积分 $m$ 份独立条件信号的高斯似然给所有两两内积之和的指数，对 $k=\binom m2$ 对作 Hölder 得
$$
    \int f^m\,d\gamma\le g(kat\mathbf1_D,Y)
                  \le\sqrt{g(2kat\mathbf1_D,Y)} .
$$
取普通期望即得。

## 有正距的真外端

设 $D$ 的窗支撑在半径 $r\asymp R$ 的球内，距球面至少 $\delta R$，$0<\delta<1$。$W$ 是仅看球外场和独立噪声的任意读数。则
$$
             \log\mathbb E\sqrt{g(at\mathbf1_D,W)}
                               \le C_a (1+\delta^{-q}) .           \tag{4}
$$
此处 $g$ 的条件律改为给定 $W$。令 $\Theta$ 是关于该球的反演。由[径向配对](../isolation/volume.md)对一切内侧实磁多项式 $P$ 有
$\|\mathbb E[P\mid W]\|_2^2\le \mathbb E[P\Theta P]$。逐项用于 $g$，得到
$$
       \mathbb E g(at\mathbf1_D,W)
             \le\mathbb E\exp\left(at\sum_{i\in D}X_i\,\Theta X_i\right).
$$
右端逐阶可把窗换成非负上盖，再补齐两色。按[磁窗增压](../coboundary/power.md)及反演同律，固定表的指数展开均绝对收敛。

以下对同场反演的重叠给出任意固定剂量估计。取 $U=\sqrt t X_D$，$V=(U,\Theta U)$，$M$ 为 $V$ 单色协方差，$J$ 交换两侧。由反演对称，$JM=MJ$。记 $M_0$ 为 $U$ 的单色协方差，交叉块逐项至多 $M_0$。事实上以球心为原点、$x,y$ 在球内时，交叉二点为
$$
       c\left(|x-y|^2+
          \frac{(r^2-|x|^2)(r^2-|y|^2)}{r^2}\right)^{-q/2},
$$
同时至多 $C(\delta R)^{-q}$。因而
$$
         \operatorname{tr} M^2\le C,\qquad
         0\le\operatorname{tr}(JM)\le C\delta^{-q},\qquad
         \log\mathbb E e^{A\|M V\|^2}\le C_A\quad(A<\infty).
$$
前两式用[磁重叠 (6)](hierarchy.md#协方差矩阵的近远两部分)及窗数 $O(R^3)$。最后一式把平方范数按两块输入分开，用 Hölder 与单侧同律，再按单侧磁矩逐项非负把交叉矩阵换成 $M_0$，归结到[磁重叠 (2)](hierarchy.md#结论)。

置 $O=\sum U_i\cdot\Theta U_i$，两色求和，$P(z)=\log\mathbb E e^{zO}$，$C_z$ 为按 $e^{zO}$ 增权后的单色二阶矩矩阵，$D_z=\operatorname{tr}(M C_z)$。由[一次配对](hierarchy.md#一次配对和一条迹递推)的指定端头论证，仍有 $C_z\le M+z M J C_z$ 逐项成立。此处两个端头在同一份场上。反演窗若触及无穷远，先按球内原窗删掉球心的极小邻域，再用反演同律与单窗矩界取极限。故对 $0\le z\le a$，
$$
    0\le P'(z)\le C\delta^{-q}+zD_z,\qquad
    D_z\le C+\tfrac z2\mathbb E_z\|MV\|^2 .
$$
相对熵给 $A\mathbb E_z\|MV\|^2\le C_A+z P'(z)-P(z)$，而 $P(z)\ge0$。取 $A>1+a^3$，代回即可吸收 $D_z$，得到 $P(a)\le C_a(1+\delta^{-q})$，故有 (4)。

## 只反复付一条薄带

取固定 $a\ge2$。以同一中心划分半径 $r_k R$ 的嵌套球，$r_0$ 足以包含原目标，$r_{k+1}=r_k+(k+1)^{-2}$。以窗中心计，令 $A_k$ 为球内坐标，$B_k=A_{k+1}\setminus A_k$，记
$$
      F_k=\log H(at\mathbf1_{A_k};u),
      \qquad u'=u\mathbf1_{B_k^c}.
$$
先仅把 $B_k$ 的观测转成补充读数。再用对数凸性拆分补充读数，得
$$
\begin{aligned}
 F_k
 &\le\log H(at\mathbf1_{A_k}+t\mathbf1_{B_k};u') \\
 &\le\tfrac12\log H(2at\mathbf1_{A_k};u')
            +\tfrac12\log H(2t\mathbf1_{B_k};u')\\
 &\le\tfrac12\log H((2a+1)t\mathbf1_{A_k};
                                  u\mathbf1_{A_{k+1}^c})
            +\tfrac12 F_{k+1}.
\end{aligned}                                                      \tag{5}
$$
最后一步在第一项中再用 (3) 转掉 $A_k$ 的观测。第二项恢复全部观测并扩大目标。**传给下一级的剂量至多 $at$**，与第一级支出的 $(2a+1)t$ 无关。

当 $k<N=\lfloor c\sqrt R\rfloor$、$c$ 足够小时，两个半径的中分球把第一项的两侧所有窗以至少 $R/[4(k+1)^2]$ 的余量隔开。
由 (4) 得
$$
               F_0\le C_a\sum_{k<N}2^{-k}(k+1)^{2q}+2^{-N}F_N .
$$
最后一项只需粗界。给定全部信号后 $H$ 只会更大，从而
$$
                 F_N\le\log\mathbb E\exp(at\|X_{A_N}\|^2/2)
                                                 \le C_a(1+R^B).
$$
最后一步将至多 $C R^3$ 个坐标用 Hölder 分开，每枚窗承受至多 $C_a R^q$ 的平方指数。由[单窗固定幂](../coboundary/power.md#结论)有 $\mathbb E\exp(c|X_i|^p)\le C$，某个 $p>2$，因此任取 $B\ge qp/(p-2)$ 即可。于是 $F_0\le C_a$，完成 (1)、(2)。

在一段固定比的时间内，(1) 结合 Jensen 也给本盒 $\int\|\operatorname{Cov}(X_D\mid Y_t)\|_{\rm HS}\,dt$ 的一切指数矩。直接把不同级或不同位置的这些界相乘缺少依据。要用到[创新流](ordered.md)，还需沿跨尺度链的联合控制与隔块传播的空间衰减。
