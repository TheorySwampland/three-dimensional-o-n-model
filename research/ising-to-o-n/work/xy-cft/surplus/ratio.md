# 同二次场的两表差与正角密度比

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，先取全格自由穷竭。用[易轴尺度](full.md)的一荷、二荷单位 $a_s,b_s$。同一格距给两组齐次场
$$
        h_\pm=t_\pm H_s,\qquad \lambda_\pm=u/\Gamma_s,\qquad
                 0<t_-\le t_+\le C,\quad c\le u\le C
$$
其中 $c>0$。以 $\mu_\pm$ 记两表，差分 $\delta=\mu_+-\mu_-$，$m_\pm=\mu_\pm X_0,\ U_\pm=\mu_\pm W_0$，$W_i=\cos2\theta_i$。令
$$
       A=\frac{m_+-m_-}{a_s},\qquad B=\frac{U_+-U_-}{b_s},\qquad
       D=1-\frac{\rho_-(0)}{\rho_+(0)},\qquad
                      D_*=D+(t_+-t_-).
$$
$\rho_\pm(0)$ 是 $Q_s$ 内**全部**格点角在零角型处相对积 Haar 的密度。固定 $s$ 时该有限维密度连续严格正，由条件 Gibbs 核即可。

## 结论

无需 W。对 $0<\epsilon<1/2$，
$$
    \boxed{\qquad
       A+B\lesssim D,\qquad
       B\lesssim_\epsilon D_*^{1/2+\epsilon} A^{1/2-\epsilon}.
    \qquad}                                                         \tag{1}
$$
特别若[轴上间断](tangent.md)存在，则存在 $t_\pm\to0$、$u\to u_0$ 的一列两表，$A\to0$、$t_+-t_-=o(A)$，且每个固定 $\eta>0$ 都有
$$
                          D\gtrsim_\eta A\log^{2-\eta}(1/A).         \tag{2}
$$
故只要正角密度比的增量至多 $C A\log^{2-\eta_0}(1/A)$，某个 $\eta_0>0$，便可排除间断。还未证明这个上界。

## 正的差分概率

对 $Q_s$ 上任意真角表 $\theta$，有
$$
          \rho_+(\theta)/\rho_-(\theta)\le \rho_+(0)/\rho_-(0).
$$
先在有限盒按 $h$ 插值。对数比的导数用给定 $Q_s$ 角后的 $X_i$ 条件均值，逐点以[全对齐 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)上盖，二次项也是整数角形式。固定内部表后送自由穷竭，密度收敛由条件核的连续有界性。故 $0\le D<1$。$D=0$ 时两表在盒内相同，以下设 $D>0$。在该盒定义
$$
             \pi=\frac{\mu_--(1-D)\mu_+}{D},
                        \qquad\delta=D(\mu_+-\pi).                  \tag{3}
$$
这是正概率。对盒内任意非负权的一荷实窗 $S$、二荷实窗 $V$，任意正整数 $n$ 有
$$
                   \pi S^{2n}\le\mu_+S^{2n},\qquad
                   \pi V^{2n}\le\mu_+V^{2n}.
$$
确实 $\delta$ 作用于非负 Fourier 系数的读数非负。于是对任意固定个数的窗，若每窗是边长 $r\le s$ 盒中的均匀平均再除以自己的 $a_r$ 或 $b_r$，其任何固定多项式的差分都为 $O(D)$。只需在 $\pi$ 中用 Hölder，而 $\mu_+$ 中应用[混合场指数矩 (3)](bulk.md#固定支撑的指数矩及局部密度)于各窗相应尺度。取边长 $s$ 的窗即得 (1) 的第一项。

## 保留每种增量的高矩

令 $V,S$ 为上节两个归一化窗，边长同为 $r$。写
$$
                    A_r=A a_s/a_r,\qquad B_r=B b_s/b_r .
$$
则对每个 $\alpha\in(0,1)$ 有
$$
       0\le\delta(V S)
          \lesssim_\alpha D^\alpha
                   [A_r^{1-\alpha}+B_r^{1-\alpha}].                 \tag{4}
$$
下面给出适用于这里的增序比较。对两表纵振幅取[有序耦合](equal.md#从二点到各阶)。固定两表振幅，纵号是两张条件 Ising 图，耦合与场、窗中各坐标权均逐点有序。记其条件期望为 $E_\pm$，记 $V_\pm$ 为两表的二荷窗值，已经由振幅给定，故 $V_+\ge V_-$。在此条件下 $E_+ S\ge E_- S$，并且对于任意偶凸函数 $f$，
$$
                               E_+ f(S)\ge E_- f(S).
$$
确实加一公共固定正端，铁磁 Ising FK 开边随耦合增加可作包含耦合。固定开边后，窗是独立公平簇号的非负线性组合，连到公共端的部分为正数。对不接公共端的系数，增大其值只增加任意凸函数的条件均值。对接公共端的总系数，用偶凸函数经其它公平号平均后仍偶凸。合并两簇若都不接公共端，以 $\pm(a+b)$ 替代原来 $\pm(a+b),\pm(a-b)$ 的混合，只会增大凸均值。合并到公共端也由偶凸及 $a+b\ge|a-b|$ 得出。

固定 $n\ge1$，有多项式
$$
 G(v,x)=(v+x^2)^{2n+1}+v^{2n+1}+C_n(x^2+x^{4n+2}),\qquad
 F(v,x)=K_n(G(v,x)+v)+v^{2n}x .
$$
取 $C_n,K_n$ 充分大，则 $G$ 对 $x$ 偶凸，$\partial_v G\gtrsim_n v^{2n}+x^{4n}$，$\partial_v F\ge0$。第一点是因为 $x$ 的二阶导数中可能为负的部分只在 $|v|\lesssim_n x^2$ 时出现，量级至多 $C_n' x^{4n}$。最后一点用 $|v|^{2n-1}|x|\lesssim_n 1+v^{2n}+x^{4n}$。

在 $\delta G(V,S)$ 和 $\delta F(V,S)$ 中，先改条件符号图及 $S$ 的系数，再改 $V$，两步都非负。分别保留 $G$ 的第二步和 $F$ 的第一步的一部分，结合 (3) 的多项式界得
$$
   E\big[(V_+-V_-)E_+ S^{4n}\big]\lesssim_n D,\qquad
   E\big[V_-^{2n}(E_+ S-E_- S)\big]\lesssim_n D .
$$
又 $E(V_+-V_-)=B_r$、$E(E_+ S-E_-S)=A_r$。将 $\delta(V S)$ 拆成上述两种非负增量分别乘 $E_+ S,V_-$，对各项保留增量作权应用 Hölder 即得 (4)，取 $n$ 足够大并用 $A_r+B_r\lesssim D$。条件 Ising 比较可先在有限自由盒作，此时用实际各项期望，最后才送自由穷竭并用 (3)。

## 四荷在近对上的求和

用 $C_\pm(P)=\langle z^P\rangle_\pm$ 表带号整数表，$\delta C=C_+-C_-\ge0$。取边长 $r$ 的两座格盒 $I,J$，分别靠近 $0$、$40r e_1$，取 $r\le c_0s$，$c_0$ 充分小。对 $I$ 中任意边长 $l\le r$ 的子盒 $L$，
$$
        \operatorname{Av}_{i,j\in L,\ x\in J}
               \delta C(2i+2j-x)\lesssim D_*\, b_r^2 a_r .           \tag{5}
$$
取两座互离的半径 $8r$ 盒，使 $L,J$ 各在其八分之一内，且两座大盒都在 $Q_s$ 内。给出它们外部后，两个局部核独立。由[任意外角下的小窗四荷 (2)](guard.md#小窗四荷)，条件下的 $Y_L=(\operatorname{Av}_{i\in L}z_i^2)^2$ 及 $\bar Z_J$ 的期望分别至多 $C b_r^2,C a_r$，改变两座盒内的一次场时各多付 $C(t_+-t_-)$。其余只需比较同一个有界条件均值在两种外表中的积分，由 (3) 其差至多为上确界乘 $2D$。这就证明 (5)。这里不要求给定外部以后 $\pi$ 自身满足同一 Gibbs 核。

由于[有场二荷轴核 (1)](record.md#结论)和[全部半径](full.md#全尺度输入)，
$$
                  C_-(2i-2j)\lesssim b_{1\vee |i-j|_\infty}^2 .
$$
确实在两点距离处取上盖，沿最大坐标作反射 Cauchy 后用轴核。于是
$$
       \operatorname{Av}_{i,j\in I,\ x\in J}
              \delta C(2i+2j-x)\ C_-(2i-2j)
                                     \lesssim D_* b_r^4 a_r .       \tag{6}
$$
对距离为 $l$ 量级的一档用 $O((r/l)^3)$ 座边长与 $l$ 同阶的子盒覆盖，见[近对分盒](spread.md#两对近点的核)，再用非负性、(5)。每档归一系数至多 $C(l/r)^3(b_l/b_r)^2$，按[全尺度 (3)](full.md#全尺度输入)可和。关键是 (5) 按外尺度计两个同号双荷的均值，不再另付子盒的 $b_l^2$。

## 分母及 Gram 式

若 $r$ 充分大、$c_0$ 充分小，有
$$
                \operatorname{Av}_{i\in I,\ x\in J} C_-(2i-x)
                                      \gtrsim m_- b_r .             \tag{7}
$$
固定 $i$ 及 $x,x'\in J$ 互距至少 $r/4$。用[补奇偶标记](../pulse/tilt.md#加一枚补奇偶的标签)和[两表交换 (3)](../../non-gaussianity/radiallaw/charge.md#任意标号同时换表)，第一表放 $2i-x-x'$，第二表放 $i$ 与补奇偶标记。冻结一枚 $i$，指定移动另一枚。把平方根和平方后损失常数得
$$
 \begin{aligned}
        C_-(2i-x-x')m_- \lesssim {}&
                 C_-(2i-x)C_-(i-x')
                +C_-(2i-x')C_-(i-x)\\
                &+ U_- C_-(i-x-x').
 \end{aligned}
$$
左侧由[三点下界](../../embedding/association/harmonic-bridge.md#结论)、Ginibre 至少为 $c m_- b_r g_r$。右侧普通二点上盖为 $C g_r$，最后一个三点由带补奇偶标记的普通配对上盖为 $C m_- g_r$。而 $U_-\lesssim b_s\ll b_r$，选 $c_0$ 后可吸收。对 $x,x'$ 求均值即得 (7)。

在[有序两表 Gram (6)](bulk.md#一枚腿的差给全部局部磁矩)取 $P=x,\ D'=4i-x$。先平均 $D'$ 向量的 $i$，再对 $x$ 用 Cauchy。第一向量范数平方为 $A a_s/2$，第二向量的平均平方由
$$
           2[4i-x,4j-x]
                  \le\delta C(2i+2j-x) C_-(2i-2j)
$$
及 (6) 即可。交叉项的两项分别为 $\delta U C_-(2i-x)$ 与 $-U_- \delta C(2i-x)$，故由 (7)，
$$
     B b_s m_- b_r
        \lesssim \sqrt{A a_s D_* a_r}\ b_r^2
                 + b_s \operatorname{Av}_{i,x}\delta C(2i-x) .
$$
第二项的平均由 (4) 上盖，因 $\delta(W_i X_x)$ 是两种非负荷增量的平均。除以 $b_s a_s b_r$，由 $m_-\asymp a_s$ 得
$$
   B\lesssim_\alpha
         \sqrt{A D_*}\ \frac{b_r}{b_s}\sqrt{\frac{a_r}{a_s}}
      +D_*^\alpha\left[
         A^{1-\alpha}\left(\frac{a_r}{a_s}\right)^\alpha
       + B^{1-\alpha}\left(\frac{b_s}{b_r}\right)^{1-\alpha}
                                         \frac{a_r}{a_s}\right].   \tag{8}
$$

## 参数选择

设 $y=A/D_*$ 很小且正，$y$ 有固定正下界时 (1) 已知。记 $K=s/r$，在 (8) 中取 $\alpha$ 充分小。由[严格历史幂 (1)](../aperture/kernel.md#原格的接线谐波与真盒条件密度)，有固定 $\gamma>0$ 使
$$
       (b_s/b_r)^{1-\alpha} a_r/a_s\lesssim K^{-\gamma}
$$
对全部充分小的 $\alpha$ 成立。另两项仅需 $b_r/b_s\lesssim K^{3/2}$，$a_r/a_s\lesssim K^{3/4}$。用 Young 吸收含 $B$ 项得
$$
             B/D_*\lesssim_\alpha
                  \sqrt y\, K^2 + y^{1-\alpha} K^\alpha
                           + K^{-\gamma/\alpha}.
$$
取 $K\asymp y^{-\epsilon/3}$，再按 $\epsilon$ 取充分小的 $\alpha$，即得 (1)。若如此选择的 $r$ 取整后不够大，则 $s\lesssim y^{-\epsilon/3}$，直接取 Gram 两指标 $x,3x$。第二向量的范数平方至多 $D$，由 (3)。于是
$$
           B\lesssim A+\frac{\sqrt{A D}}{b_s\sqrt{a_s}}
                    \lesssim A+\sqrt{A D_*}\ s^2
$$
亦足够。$A=0$ 时同一单点式给 $B=0$。

最后，[间断对数条件](tangent.md#一个仍缺的充分条件)的对角选择中，每次先固定 $z,z'$，再把 $\delta$ 取得相对 $m(z')-m(z)$ 任意小，故可令 $t_+-t_-=o(A)$。沿这列有 $B\gtrsim A\log(1/A)$。在 (1) 中取 $\epsilon$ 足够小便得 (2)。
