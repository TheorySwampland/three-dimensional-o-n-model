# 小盒外任意质量时的标量边界代价

**研究推导，待复核。** 本页准备[零增量小盒的比较](interior.md)。目标是将一份终点标量高斯行列式与全格无质量行列式相接。约定实标量二分量、每个实分量二次作用带 $1/2$。

## 几何和两个作用

用[确定磁核的消元 (1)](../convex/magnetic.md#跨层极小化)，$s=5^j>1$ 为每个终点块边长，$p_s$ 为普通块平均。确定细圆周键在两种情况下为 $A$ 或 $0$，以 $\sigma$ 表示。以 $P$ 表一个大的终点格步数，$R$ 为固定大数，$L=RP$，$\Lambda$ 为中心在原点半径 $L$ 的终点站立方。允许格点取整。$A$ 在半径 $C_0 P$ 的块并外恒平坦且代表为一，$R\gg C_0$。软钉隙、加权逆及各终点核 $K_\sigma$ 的指数尾一律假设如[磁核 (3)–(5)](../convex/magnetic.md#跨层极小化)，常数固定。$N$ 等层号在本页省略。先在全格，亦可在边长充分大的环面，$L$ 在送体积时固定。写
$$
    (Z,K_\sigma Z)=
           \min_v\left\{\frac1s(v,\mathcal L_\sigma v)
                        +\alpha_s\sum_z|Z_z-p_s v(z)|^2\right\}.
$$
这只是用 $v=\sqrt s\,u$ 换元。给定 $\Lambda$ 外的 $Z=\omega$，再对里面的 $Z$ 求极小值，得
$$
        E_\sigma(\omega)=
        \min_v\left\{\frac1s(v,\mathcal L_\sigma v)
                 +\alpha_s\sum_{z\notin\Lambda}
                                    |\omega_z-p_s v(z)|^2\right\}.
$$

记细极小点 $v_\sigma$，$m_\sigma=(p_s v_\sigma)|_\Lambda$，$C_\sigma=(K_{\sigma,\Lambda\Lambda})^{-1}$。两实分量等价地用复 Hermitian 矩阵按实部读能量。给定外值后的高斯配分比为
$$
      \exp\{-D_\Lambda-(E_A(\omega)-E_0(\omega))/2\},\qquad
            D_\Lambda=\log\det_{\mathbb C}K_{A,\Lambda\Lambda}
                             -\log\det_{\mathbb C}K_{0,\Lambda\Lambda}.
                                                                    \tag{1}
$$
对内区任一 $b^3$ 站立方平均 $\ell_b$，有
$$
       \|C_\sigma\|\le C L^2,\qquad
       (\ell_b,C_\sigma\ell_b)\le C/b,\qquad
            \|C_\sigma\ell_b\|_\infty\le C/\sqrt b.                 \tag{2}
$$
后两式也包括单点。事实上 $C_\sigma$ 等于 $\alpha_s^{-1}I$ 加 $s\,p_s$ 与其伴随（系数 $s$ 只取一次）夹住
$$
        (\mathcal L_\sigma+
                 \alpha_s s^{-2}\mathbf1_{\Lambda^c}P_s)^{-1}.
$$
其中 $P_s=s^3p_s^*p_s$。由外区的[块隙](adaptive.md#磁核的统一常数)或直接用外区普通 Poincaré，连上含内区的双倍盒中模长 Poincaré，括号下界为 $c/(Ls)^2$。外部平坦，所用站规范为一。又按型可把软钉换成在内区外固定比例余量以远的全质量 $c/s^2$，保留 $c\mathcal L_\sigma$。再由逐路径取模，在全格以上界 $C G_{\mathbb Z^3}(x-y)$ 控制对应二次型。平均得第二式，最后一式用 Cauchy。环面先送体积即可，也可取足够大周期。


## 用内区的调和量控制差额

令 $\eta$ 为细格实切口，半径 $2 C_0 P s$ 内为零，$3 C_0 P s$ 外为一，一步差至多 $C/(P s)$。以 $\bar\sigma$ 表另一个背景，有
$$
 \begin{aligned}
     E_{\bar\sigma}(\omega)-E_\sigma(\omega)
       +\|\eta_s m_\sigma-m_{\bar\sigma}\|_{C_{\bar\sigma}^{-1}}^2
            &\le J_\sigma,\\
     J_\sigma&=\frac C{s(Ps)^2}
           \sum_{|x|\le4 C_0 P s}|v_\sigma(x)|^2 ,
       \qquad
     \eta_s m_\sigma=(p_s(\eta v_\sigma))|_\Lambda .
 \end{aligned}                                                       \tag{3}
$$
把 $\eta v_\sigma$ 用作另一背景的试函数，它在磁场改变处及邻域为零。能量相对原值的改动只来自内部切口，因极小方程可扣去 $(1-\eta^2)v_\sigma$ 与 $\mathcal L_\sigma v_\sigma$ 的配对，剩下逐键
$s^{-1}|D\eta|^2\operatorname{Re}(\bar v_\sigma(x)U_{xy}v_\sigma(y))$。对另一背景以固定的 $\eta_s m_\sigma$ 再求极小，得 (3)。若 $J_\sigma\le\delta$，本文也需在同一外值下控制另一极小点。取
$$
                 S_\sigma=\sup_{|x|\le Ls/3}|v_\sigma(x)|.
$$
在 $\Lambda$ 内 $v_\sigma$ 磁调和，故模长次调和。两份背景在半径 $2 C_0 P s$ 以外都平坦。


有不依赖外值的双向控制
$$
      S_{\bar\sigma}\le 2 S_\sigma,\qquad
      |E_A-E_0|\le C P S_\sigma^2,\qquad
      \|m_{\bar\sigma}-m_\sigma\|_\infty\le C\sqrt P S_\sigma .
                                                                    \tag{4}
$$
取 $R$ 足够大。为证，令 $u=v_{\bar\sigma}-\eta v_\sigma$，则由试函数到极小点的精确能量差
$$
     s^{-1}(u,\mathcal L_{\bar\sigma}u)
          +\alpha_s\sum_{z\notin\Lambda}|p_s u(z)|^2
               \le J_\sigma+J_{\bar\sigma}.
$$
故 $\|u\|_2^2\le C L^2s^3(J_\sigma+J_{\bar\sigma})$，由 (2) 证明的外钉隙。$u$ 在半径 $Ls/3$ 的球壳附近有宽 $c Ls$ 的普通调和余量，因而
$$
        \sup_{|x|\simeq Ls/3}|u(x)|
                    \le C L^{-1/2}(J_\sigma+J_{\bar\sigma})^{1/2}.
$$
这里只需在边界一格厚度。所用内估计可直接将调和 $u$ 乘半径 $cLs$ 切口，以格 Green 核还原，在切口带上求和分部。按[Green 差分](../gauge/green.md#粗协方差和插值)，该行系数是 $G$ 乘切口二次差分及 $\nabla G$ 乘切口一次差分之和，至多 $C(Ls)^{-3}$。对内点另作一步差则至多 $C(Ls)^{-4}$。本页也使用对应的上确界一阶内估计。

由次调和最大值原理，
$S_{\bar\sigma}\le S_\sigma+C R^{-1/2}(S_{\bar\sigma}+S_\sigma)$，
吸收即得首式。再用 (3) 两次及 (2) 单点界、$|\eta_s m_\sigma-m_\sigma|\le 2S_\sigma$，得其余两式。

## 只用大块平均

允许对 $\omega$ 用任意质量至多 $C$ 的正测度，若在距中心 $L/4$ 与 $3L/4$ 间的任意 $b^3$ 站立方中
$$
                  E|\ell_b m_\sigma|^2\le C/b                      \tag{5}
$$
（取 $b$ 为五的幂，允许指定一次固定层级的五进分割），且有 $E S(2/3)^2\le C L^C$，则
$$
                   E S_\sigma^2\le C'/L .                          \tag{6}
$$
常数与 $s$ 无关。在以下使用中多项式指数为固定有限数。

给出细节。以 $S(t)=\sup_{|x|\le tLs}|v_\sigma(x)|$，$1/3\le t\le2/3$。令 $t_0=1/3$，$t_{j+1}-t_j=2^{-j}/8$，记 $\rho_j=2^{-j} L$，取足够小固定 $c_1>0$。当 $c_1\rho_j\ge1$ 时，用 $c_1\rho_j/5<b\le c_1\rho_j$ 的五进立方块覆盖 $t_jLs$ 的边界。至多 $C c_1^{-3}2^{3j}$ 块。每块内 $v_\sigma$ 与其块均值 $\ell_b m_\sigma$ 之差至多 $C c_1 S(t_{j+1})$，由上述格调和内估计。故
$$
       \|S(t_j)\|_{L^2}
          \le C_{c_1}2^{2j}/\sqrt L + C c_1\|S(t_{j+1})\|_{L^2}.
$$


在最后不足一个块时，用粗多项式上界。先固定 $c_1$ 充分小，使 $C c_1$ 乘四小于一且迭代 $\log_2 L+O_{c_1}(1)$ 次后压掉上述固定多项式，即得 (6)。在 $\omega$ 只支在固定倍 $L$ 盒且 $\|\omega\|_\infty\le C L^C$ 时，所需粗界直接由 $v=0$ 试探、外钉隙及半径 $2Ls/3$ 的普通调和内估计给出。

## 接到无质量行列式

记 $d_{>h}$ 为[逐层的复行列式差之和](../convex/pinned.md#结论)，$h$ 在本页代表终点，全部细到粗的软钉合成为上面同一 $s,\alpha_s$。以 $\mathcal D(A)$ 表无限格无质量行列式，按[闭路定义](determinant.md#结论)，这里直接用紧支 $A$。则
$$
                  |\mathcal D(A)-d_{>h}-D_\Lambda|\le C/R            \tag{7}
$$
在先送体积后成立。

确实在细格加入普通正调节质量 $\mu$，两种背景都使用。全细高斯配分之比先用终点软钉增广，分出 $e^{-d_{>h,\mu}}$。再给定外面的 $Z$，按 (1) 积掉内区。余下的外边缘在两种背景下均是正概率高斯，故
$$
       -\tfrac12 E_A(E_A(\omega)-E_0(\omega))
         \ \ge\ \log(Z_A/Z_0)+d_{>h,\mu}+D_{\Lambda,\mu}
         \ \ge\ -\tfrac12 E_0(E_A(\omega)-E_0(\omega)).
$$
这里 $E_\sigma(\omega)$ 加入同一调节质量，用不同下标的期望读取。由 (3) 从上端只需界 $E_A J_A$，从下端只需 $E_0 J_0$。正质量的切口证明不变。


$v_\sigma$ 即细标量乘 $\sqrt s$ 后对外部终点标量的条件均值。其二阶矩等于每实分量 $s$ 乘下列两逆对角元之差，
$$
       (\mathcal L_\sigma+\mu^2)^{-1},
                \qquad
       (\mathcal L_\sigma+\mu^2+
                             \alpha_s s^{-2}\mathbf1_{\Lambda^c} P_s)^{-1}.
$$
第二份至少为内盒 Dirichlet 逆延零。于是差的对角元至多是走出内盒又返回该点的游走权，逐项取模。先送体积后，离内盒边界 $cLs$ 时这至多 $C/(Ls)$，只需在首次出去时用普通无限格 Green 核的返回界。因此 $\limsup E_\sigma J_\sigma\le C/R$。先固定各格距及 $\mu$，再送体积及 $\mu\downarrow0$。全细配分用[有质量闭路展开](../convex/pinned.md#有质量回路界)及非负单调收敛，各带钉核及其差由[软钉局部逆尾](../convex/magnetic.md#远离核心时的局部核)直接取极限，得 (7)。
