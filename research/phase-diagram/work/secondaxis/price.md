# 弯折轮廓的真空代价与沿线平均

**研究推导，待复核。** 三维最近邻零场 XY。把[平面周长上界](../xy/perimeter.md#真空二阶矩的局部近似)推广至[实际切面](../solid/contact.md#切面、次序和判据)产生的弯曲边界，允许逐键任意削弱。下述估计还给出轮廓局部替换、去掉低频和沿线平均的误差。它们可用于[同时改变一组键](../solid/real.md#路径的自由度)，尚不足以控制该文的多线配分比。

## 线长与局部改动

有限自由子图取 $0\le J_e\le\beta_c$，在全格上用零补齐。每条键取坐标正向。记
$$
 H_J(A)=\log Z_J(0)-\log Z_J(A),\qquad
 Z_J(A)=\int\exp\Big(\sum_e J_e\cos(\nabla_e\theta+A_e)\Big)\,d\theta .
$$
下文的 $A$ 可取任意有限支撑实延拓。加梯度、逐键加 $2\pi$ 的整数倍都不改变 $H_J$。写 $F=dA$ 为有向方格和，即 $F_{ij}=\nabla_i A_j-\nabla_j A_i$。按每格的起点计位置，用最大范数。设
$$
 M=\sum_f |F(f)|,\qquad
 \sup_x\sum_{|f-x|\le r}|F(f)|\le C_*r\qquad(r\ge1).
$$
令 $\mathcal C_J$ 为无相位真空净流协方差的二次型，$\mathcal C_*$ 为全格 $\beta_c$ 的同一二次型。则
$$
 \boxed{\quad
     0\le H_J(A)\le\tfrac12\mathcal C_J[A]
                 \le \tfrac12\mathcal C_*[A]\le C M .
 \quad}                                                             \tag{1}
$$
这里常数可依赖 $C_*$。若 $B$ 和 $B+A$ 在原图上均等价于逐键 $0,\pi$，则不要求 $B$ 的轮廓有任何几何条件，仍有
$$
                |H_J(B+A)-H_J(B)|\le\tfrac12\mathcal C_J[A].
                                                                    \tag{2}
$$
故替换轮廓的一段时只按差的线长估计。对任意 $0\le J'\le J$，把 (2) 的 $H_J$ 换为 $H_J-H_{J'}$ 时右端至多乘二。

[两列方向的 Cauchy 比较](../solid/odd.md#真空的通量代价)给 $\nabla_A^2 H_J(B)\preceq\mathcal C_J$，在所有实 $B$ 成立。[相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)给 $H_J\ge0$ 及 $\mathcal C_J\preceq\mathcal C_*$，后一式先在大盒中比较，再取全格自由极限。对全为 $0,\pi$ 的表，由取反对称性一阶导为零，等价的表也一样。从两端各展开一次便得 (2)。

由[严格幂](../xy/endpoint.md#结论)和[电流谱估计 (4)](../../../ising-to-o-n/work/infrared/plane.md#从自旋异常指数到电流增益)，$\mathcal C_*$ 的 Fourier 乘子至多为 $C|k|^\eta$，可固定 $0<\eta<1/2$。净流无散，故乘子消去离散梯度。记 $a_j=e^{\mathrm i k_j}-1$。由
$$
 \sum_{i<j}|a_i\widehat A_j-a_j\widehat A_i|^2
                 =|a|^2|\mathrm{proj}_{a^\perp}\widehat A|^2
$$
可得
$$
       \mathcal C_*[A]\le C\int_{[-\pi,\pi]^3}
                                  |k|^{\eta-2}|\widehat F(k)|^2\,dk.
$$
当 $l\ge1$ 时，
$$
        \int_{|k|\le 1/l}|\widehat F(k)|^2\,dk\le CM l^{-2}.
                                                                    \tag{3}
$$
确实用在该球上至少为一、在二倍球外为零的非负光滑截断，取固定轮廓缩放。物理空间卷积核至多为 $Cl^{-3}(1+|x|/l)^{-5}$。对每个固定方格，把其余方格按二进距离划分，局部线长条件给出所需的 $O(l)$。故半径 $1/l$ 的二进频带在前一式中的贡献至多 $CM l^{-\eta}$，较高频率直接用 Parseval。相加即得 (1)。

若有 $M_0$ 个原图内的方格上 $F=\pi\bmod 2\pi$ 且每条周界边强度至少 $b>0$，还有 $H_J(A)\ge c_b M_0$。取互不共点的固定比例方格，单独保留这些圈并把强度降到 $b$，用单圈正概率有奇净数和相位单调性即可。

## 用管内实相位逼近

任取整数 $l\ge1$，存在仅支于 $F$ 的 $Cl$ 邻域的实边表 $A^{(l)}$，不依赖 $J$，使
$$
 \begin{aligned}
     |H_J(A^{(l)})-H_J(A)|&\le CM l^{-\eta/2},\\
     H_J(A^{(l)})-H_J(A)&\le CM l^{-\eta}
               \qquad(A\text{ 等价于逐键 }0,\pi).
 \end{aligned}                                                       \tag{4}
$$
第二行是单向的。取 $\psi_l$ 为支于边长 $O(l)$ 的离散光滑概率核，由固定非负光滑函数采样归一所得，使 $|\widehat\psi_l(k)|\le C(1+l|k|)^{-4}$。用 (3) 按二进频率相加给 $\mathcal C_*[\psi_l*A]\le CM l^{-\eta}$。

$A-\psi_l*A$ 等价于所需的管内表。事实上对一个单位步有 $\nabla_j A_i=\nabla_i A_j+F_{ji}$。沿坐标最短路相加，任意半径 $O(l)$ 内的平移差均为一个梯度与 $F$ 在管内各平移分量的和。再按 $\psi_l$ 平均即可。

对任意 $B,D$，非负性与 Hessian 上界给
$$
 0\le H_J(B+tD)\le H_J(B)+t\,\partial_D H_J(B)+t^2\mathcal C_J[D]/2 .
$$
取一切实 $t$ 得 $|\partial_D H_J(B)|^2\le2H_J(B)\mathcal C_J[D]$。沿线积分或代回 $t=1$ 并互换两端，得 $|\sqrt{H_J(B+D)}-\sqrt{H_J(B)}|\le\sqrt{\mathcal C_J[D]/2}$。取 $D=-\psi_l*A$，用 (1) 得 (4)。第二行直接用一阶导为零。

## 沿一条线平均热导数

取 $0\le u_f\le1$，$J_f=\beta u_f$，$\beta\le\beta_c$。写
$$
       \Delta_f(J,A)=\partial_{J_f}H_J(A)
             =\langle\cos\nabla_f\theta\rangle_{J,0}
                         -\langle\cos(\nabla_f\theta+A_f)\rangle_{J,A}\ge0 .
$$
对任意键集 $S$，若每个半径 $r\ge1$ 的盒中至多有 $C_*r$ 条 $S$ 键，则对 $p>1$ 和 $l\ge1$ 有
$$
 \boxed{\quad
  \int_0^{\beta_c}\sum_{e\in S}\sum_{f:\,1+|e-f|\ge l}
     \frac{u_f\Delta_f(\beta u,A)}{(1+|e-f|)^p}\,d\beta
                       \le C_p M l^{1-p}.
 \quad}                                                             \tag{5}
$$
确实固定 $f$，由局部线长，权对 $e$ 的和至多 $C_p l^{1-p}$。余下的积分正是 $H_{\beta_c u}(A)$。同一 $\beta$ 时各锚 $e$ 必须使用共同的 $A,u$，温度积分时也固定这两张表。

举例说，假设按锚 $e$ 取任意随机变量表 $0\le L_f(e)\le1$，允许其律依赖 $\beta$。若 $\mathbb E L_f(e)\le C(1+|e-f|)^{-p}$，则 (5) 控制把核换成 $\mathbb E L_f(e)$ 后的和。它给出将 $J_f$ 乘 $1-tL_f(e)$ 时在 $t=0$ 的期望一阶损失，温度和锚平均后，对 $M\asymp |S|$ 为 $O(l^{1-p})$。在 $t>0$ 时 $\Delta_f$ 的计算图依赖 $e,L$，不能将同一原图的 (5) 直接积分到 $t=1$。

## 在实际切面取整级共同移动

在[随机切面](../solid/contact.md#切面、次序和判据)中改用整数级 $b_e-\lfloor g(z_e)\rfloor$。每一级 $S$ 共同将实乘数从一改为负一，再进入下一级。在同一级、同一参数处，所有锚共用一份相位表 $A$ 和绝对乘数表 $u$。乘数为零时该级相位可统一任选零或有向的 $\pi$。所有负乘数用穿面方向给 $\pi$ 的符号。整面翻转仍是一个梯度模 $2\pi$。该路径可直接用于[实乘数积分](../solid/real.md#路径的自由度)。

按全格零延拓，$M\le CR$，且 $F$ 和 $S$ 均满足上面的局部线长条件。具体地，每个整数深度有一条第一坐标穿边和最多一条第三坐标穿边落在给定级上。盒内若方格的穿边全部已取或全未取，有向和恰为零。其余方格在相应折线的常宽管内。零延拓只在盒壁再添若干条线。两个第三坐标端面上是第一坐标受限在常宽内的直段，两个第二坐标侧面上是每层第一坐标距 $f(z)$ 有界的点，第一坐标侧面远离切面。上述各部分每个半径 $r$ 盒内都只有 $O(r)$ 个方格。固定条数的表相加也成立。

若同时计入绝对乘数的改变，则 $-\log D(z)=H_{\beta u}(A)+\log Z_\beta(0)-\log Z_{\beta u}(0)$，后一项在单级移动时至多 $\beta |S|$。故整个扫面的每个给定参数处，真空代价至多 $CR$。取整只使给定锚对应的几何折线偏移有界，[接触指数矩](../solid/contact.md#到另一条预定线的费用)对内部折线仍适用。这里所用的补线只为证明单线代价，无须把补线加入原盒的接触核。

式 (4) 尚未将低频误差降到对数级。即使把两份管内相位分开，也不能据此断言同一自由盒的配分比会相乘。式 (5) 只估计以同一参考图计算的沿线平均，不给大幅随机削弱的指数矩。
