# 面积阶单位磁荷的散度代价

**条件定理，研究推导待复核。** 取[小磁背景](reservoir.md)的同列极限和三个记号 $X,\mathcal Z,G$。再记
$$
                 I(b)=\sup_s\{bs-G(s)\},\qquad H(F)=\int G(|F|).
$$
此处的 $I$ 一律表凸共轭。下面先取格距极限，再放大长程尺度 $L\to\infty$。不要求磁场非退化，故可能在某些外荷下得到无限费用。

## 带开端的正测度

令 $k_L=O(L^2)$，给每个 $1\le j\le k_L$ 取 $\sigma_j\in\{1,-1\}$，位置 $x_j\in\mathbb R^3$，非负光滑窗 $f_j$，支在 $x_j$ 周围固定半径内且一致有界。取 $\sum_j\sigma_j=0$，并设
$$
         \rho_L=L^{-2}\sum_j \sigma_j\delta_{x_j/L}\longrightarrow\rho
              \quad\text{于分布意义}.
$$
以 $Z_\pm=(s^1\pm\mathrm i s^2)/v_R$ 的格点测试极限为磁窗。写
$$
            D_L=\prod_{j\le k_L}Z_{\sigma_j}(f_j),\qquad
            Y_L(F)=L^{-3}X(F(\cdot/L)).
$$
$\Xi_L$ 为 $[D_L;\,\cdot\,]$ 所定义的 $Y_L$ **未归一正测度**，总质量即 $\mathbb E D_L$。这里对带源净流取极限，$X$ 的测试记号随源沿用，真空流本身没有这些开端。无须把实净流与角场实现为同一概率空间的随机变量。

对每一固定 $L$，原格逐项展开磁角色，给出有指定开端的非负权。在所有有限组紧支光滑流窗上的指数矩，由[共同极限和接触](../insertion/limit.md#背景场与碰撞处方)收敛，因而有限维测度相容。局部有界的二阶矩给分布版本，例如在各整数盒上乘固定切口再展开 Fourier 系列。每一系数二阶矩至多按频率的一个固定幂增长，由相容性拼合。以下指数紧性还给出全局缓增版本。

## 上界

对任意光滑紧支实向量表 $F$，
$$
   \boxed{\qquad
     \limsup_L L^{-3}\log \int e^{L^3Y(F)}\,d\Xi_L(Y)
        \le\inf_{\psi\in C_c^\infty}
                    \left\{\rho(\psi)+H(F+\nabla\psi)\right\}.
           \qquad}                                                 \tag{1}
$$
尤其对任意分布闭集 $C$，在弱或强对偶拓扑都有
$$
 \begin{split}
    \limsup_L L^{-3}\log\Xi_L(C)&\le-\inf_{Y\in C}J_\rho(Y),\\
     J_\rho(Y)&=
       \begin{cases}
           \displaystyle\int I(|Y|),&Y\in L^{3/2},\
                                         \operatorname{div}Y=\rho,\\
           +\infty,&\text{其余}.
       \end{cases}
 \end{split}                                                       \tag{2}
$$
测度无需先除以总质量。(2) 只给闭集方向。

为证 (1)，先取 $\psi=0$。略去 $k=k_L=0$ 的真空特例，并取 $C_0\ge1$ 大于各窗上界。给定任意 $h>0$，令
$$
                     B_L=\frac{h}{k C_0}\sum_j f_j .
$$
则 $0\le B_L\le h$。在 $\mathcal Z(B_L,F(\cdot/L))$ 的磁指数中，对每个编号的磁窗取一次指定符号，所有其余项仍非负。因此
$$
   \int e^{L^3Y(F)}\,d\Xi_L(Y)
            \le (2k C_0/h)^k\,\mathcal Z(B_L,0)\,
                                    e^{P_h(F(\cdot/L))}.
$$
即使各窗重叠，这里也可把指数拆成各编号的乘积。将 $\mathcal Z(B_L,0)$ 用复 Wick 配对上盖，按平移不变性与磁窗二阶界，每一对积分一致有界，故 $\log\mathcal Z(B_L,0)\le C h^2$。其余前因子对数为 $O_h(L^2\log L)$，以 $L^3$ 除后消失。送 $L$、$h$，按[任意方向的小背景界 (1)](reservoir.md#对齐场的定义和结论)即得所需上界。

若第 $j$ 个实际开端在 $u_j\in\operatorname{supp} f_j$，则以格边线积分精确给出
$$
          L^3Y_L(\nabla\psi)=-L\sum_j \sigma_j\psi(u_j/L)
                          =-L^3\rho_L(\psi)+O_\psi(k).
$$
据此将 $F$ 换成 $F+\nabla\psi$，误差在每项上都成立且在格距极限保留。取下确界得到 (1)。

对 (2)，$Y$ 的逐点上界为对 $F,\psi$ 取上确界的
$$
           Y(F)-\rho(\psi)-H(F+\nabla\psi).
$$
换元 $F'=F+\nabla\psi$，即分别强制散度和取凸共轭，所得恰为 $J_\rho$，见[体积阶的凸共轭](../insertion/bulk.md#上界)。并且 $I(u)\ge c|u|^{3/2}$，故次水平集强紧。对同一单位盒的任意平移、$\|F\|_{C^2}\le1$，上段取 $h=1$ 并按[单向一致上盖](reservoir.md#一根轴的锐上界)拆成三分量，即得 $L^{-3}\log\int e^{L^3Y(F)}\,d\Xi_L\le C$ 一致成立。按[局部 Fourier 系数的指数紧性](../insertion/level.md#指数紧性与上界)，将速度改成 $L^3$。这是用正测度的指数矩逐项求和，不需要总质量为一。紧集上取有限覆盖，即得 (2)。

## 总费用与相对平板

将 (2) 用于全空间，
$$
    \boxed{\quad
        \liminf_L -L^{-3}\log\mathbb E D_L
              \ge \inf_{\operatorname{div}Y=\rho}\int I(|Y|)
                =\sup_{\psi\in C_c^\infty}
                                \{-\rho(\psi)-H(\nabla\psi)\}.
                   \quad}                                         \tag{3}
$$
末式的对偶等号也允许两边无穷。事实上前一极小值作为 $\rho$ 的函数是凸的，其各有限次水平集为弱紧 $L^{3/2}$ 次水平集的散度像，故在与 $C_c^\infty$ 配对的弱分布拓扑下闭。取双共轭即得等号，直接共轭为 $H(\nabla\psi)$，逐点共轭可按有理向量简单表逼近。以此也看出 (1) 在 $F=0$ 时已直接给 (3)。

特别取两正方形磁窗阵列，边长 $AL$、轴距 $L$，逐对镜像，密度 $b$，即
$$
               \rho=b(\delta_1-\delta_0)\otimes
                               1_{[0,A]^2}\,d^2\mathbf x .
$$
令 $C_{L,A}$ 为其总读数。要求上排为正荷。每对窗的固定内缩不影响 $\rho$。则
$$
   \boxed{\qquad
       \liminf_{A\to\infty}\liminf_{L\to\infty}
                 \frac{-\log C_{L,A}}{A^2L^3}\ \ge\ I(b).
            \qquad}                                                \tag{4}
$$
取 $\psi=-s\chi_A(\mathbf x)w_A(t)$。$w_A$ 在 $[0,1]$ 线性从零升到一，随后在长度 $A$ 内线性回零，外面为零。$\chi_A$ 在正方形内等于一，在宽度 $\epsilon A$ 内降为零，梯度至多 $C/(\epsilon A)$。可先作光滑逼近。板间正柱消耗 $A^2G(s)$，其余区域按 $G(u)\le C|u|^3$ 计，每 $A^2$ 至多
$$
                 C|s|^3\left(\epsilon+A^{-2}
                                      +(\epsilon A)^{-2}\right).
$$
而 $-\rho(\psi)=bsA^2$。依次送 $A\to\infty,\epsilon\downarrow0$，再取 $s$ 的上确界。该散度变分本身在宽板极限每 $A^2$ 恰为 $I(b)$，因直柱内取 $Y=-b e_t$，柱外取零即为可行流。

若[稀疏磁窗](array.md)的可见质量为 $M$，对每一固定 $A$，复 Wick 还给 $\liminf_L(-\log C_{L,A})/(A^2L^3)\ge bM$。因此 (4) 的右侧可加强至 $\max\{I(b),bM\}$。若想证明所有小 $b$ 的费用恰为 $I(b)$，还须能推出 $M=\mu$，因为 $I(b)/b\to\mu$。仅知[自由柱荷扇区的最低能量](../insertion/canonical.md)没有给出这些具体磁窗对低能态的投影。
