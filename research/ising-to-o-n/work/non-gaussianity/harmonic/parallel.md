# 多枚同向槽合用一次复高斯积分

**研究推导，待复核。** 使用[径向导数补偿](radialgap.md)的有限高斯报告。令 $m=\lfloor N/2\rfloor\ge2$，即 $N\ge4$。把非零行按方向分组，写
$$
        w_i=\sigma_i\sqrt{a_i}\,u_g
        \quad(i\in g),\qquad
        \sigma_i\in\{-1,1\},\quad \|u_g\|=1,\qquad
                      P_g=u_g u_g^{\mathsf T}.
$$
允许各组之间不正交。对第 $g$ 组令
$$
                  k_g(R)=\sum_{i\in g}\frac1{R+c_i/a_i}
                                  \qquad(R>0).
$$
这里 $R$ 是径向变量。与分别应用[单槽估计 (5)](radialgap.md#抽出一行后的积分)相比，下面的判据不必给同方向的每一槽都支付一份完整的导数。

## 结论

对每组取 $0<\theta_g\le1$、$\beta_g\ge\theta_g/(m-1)$，取有限常数 $\gamma_g$ 满足
$$
        \gamma_g\ge
        \theta_g+(1-\theta_g)k_g(R)
          -\frac{\theta_g(m-1-\theta_g/\beta_g)}{R}
                                  \qquad(R>0).
                                                                    \tag{1}
$$
若
$$
          \sum_g\gamma_g P_g\preceq I,\qquad
                    \sum_g\beta_g P_g\otimes P_g\preceq I,
                                                                    \tag{2}
$$
则 $\boxed{H^{-1}+A\succeq D^{-1}}$，记号见[高斯回归](../onset/score.md#单个矩阵)。

例如令 $n_g$ 为组内的槽数，不管 $c_i\ge0$ 如何，只须
$$
                    \boxed{\qquad
                \sum_g\frac{n_g}{n_g+m-2}P_g\preceq I .
                       \qquad}                                      \tag{3}
$$
因为三数同取 $n_g/(n_g+m-2)$，再用 $k_g(R)\le n_g/R$ 即可。原文对 $c_i=0$ 的逐槽版本在该方向付 $n_g/(m-1)$，这里始终不超过一。

若 $K_g=\sum_{i\in g}a_i/c_i<\infty$，在 (1) 可取
$$
       \gamma_g=\theta_g+K_g\left(
           \sqrt{1-\theta_g}-
                \sqrt{\theta_g(m-1-\theta_g/\beta_g)/n_g}
                              \right)_+^2 .
$$
确实由 $x/(1+Rx)$ 的凹性，$k_g(R)\le n_g/(R+n_g/K_g)$。代入求上确界即得。各组可分开选择，亦可对部分单槽使用[已有的二阶张量条件](radialgap.md#结论)。

## 径向带权恒等式

先设所有 $c_i>0$。沿 $u_g$ 取 $m$ 个标准复坐标 $z$，置 $R=|z|^2$，固定其它所有变量。把同组因素全数保留，有
$$
           \prod_{i\in g}(c_i+x_i)
                  =\prod_{i\in g}a_i\left(R+s_i\right),
          \qquad
               s_i=c_i/a_i+\xi,\quad \xi\ge0 .
$$
偶数色时 $\xi=0$，奇数色时是该方向上末根实色的平方除以二。以下用密度 $e^{-R}\prod_{i\in g}(R+s_i)$ 的未归一积分，令 $k(R)=\sum_{i\in g}(R+s_i)^{-1}$。
对紧支光滑复函数 $f$，有
$$
 \begin{aligned}
   \int \beta_g|\bar\partial f|^2+\int \theta_g(1-k(R))|f|^2
             &\ge \int\frac{\theta_g(m-1-\theta_g/\beta_g)}{R}|f|^2 .
 \end{aligned}                                                      \tag{4}
$$
沿用[复球切向算子](radialgap.md#复高斯上的两个估计)
$E=\bar z\cdot\bar\partial,\ L_{ij}=z_i\partial_{\bar z_j}-z_j\partial_{\bar z_i}$。径向分部给
$$
      \int (1-k(R)) |f|^2
           =\int\frac{(m-1)|f|^2+
                   \Re\big(\bar f(E+\bar E)f\big)}{R}.
$$
$1/R$ 在原点可积，去掉半径 $\epsilon$ 的小球再令 $\epsilon\downarrow0$ 时边界项为 $O(\epsilon^{2m-2})$。切向交换子对任何径向权不变，包括多乘 $1/R$。因此 (4) 左减右恰为
$$
 \int\frac1R\left[
       \beta_g|Ef+(\theta_g/\beta_g)f|^2+
       \left(\beta_g-\frac{\theta_g}{m-1}\right)\sum_{i<j}|L_{ij}f|^2
                      +\frac{\theta_g}{m-1}\sum_{i<j}|\bar L_{ij}f|^2
                 \right]\ge0 .
$$
由 (1)、$k\le k_g$ 及 (4)，
$$
                \int k(R)|f|^2\le
                    \int\big(\gamma_g |f|^2+\beta_g|\bar\partial f|^2\big).
                                                                    \tag{5}
$$
这里将 $k$ 拆为 $\theta_g k$ 与 $(1-\theta_g)k$，只对前者分部。

如[单槽估计](radialgap.md#抽出一行后的积分)，不同组的全部因子可写成关于本组 $z$ 的某个全纯多项式列 $\Phi$ 的模方和。对测试列 $p$，在 (5) 中取 $f=(u_g^\top p^\nu)\Phi$，逐个复色与末实色 $\nu$ 合计，再恢复所有变量。左边是
$\sum_{i\in g}\mathbb E r_i|U_i p|^2$，右边的函数项和导数项分别沿 $P_g$ 及 $P_g\otimes P_g$ 取投影。用 (2) 合计，接[混合微分的最后一步](radialgap.md#合并各行)，得结论。$c_i=0$ 同样由连续性给出，增加正小量时 (1) 只变宽。

## 重复槽的有限图推论

取任意零场有限单位球面铁磁图，$N\ge6$，耦合 $J$ 按无向边计一次，对角为零。令
$$
       V_{ij}=\alpha^{-1}\mathbb E(s_i\cdot s_j),\qquad
          \lambda_i=\tfrac12\sum_j J_{ij}\mathbb E(s_i\cdot s_j).
$$
则有
$$
       \|J\|\le 2(m-2)
           \quad\Longrightarrow\quad
         V^{-1}+J/2\succeq\operatorname{diag}(\alpha-1+\lambda_i).
                                                                    \tag{6}
$$
先取严格不等式。按[重复槽的极限 (7)](../nullcone/diagonal.md#至多扣去一半对角)，各点重复 $n$ 个槽，$B=(n I-J/2)^{-1}$，共同 Gram 阵按 $B$ 重复，所有 $c_i=0$。则 (3) 恰为
$$
                  n B\preceq(n+m-2)\operatorname{diag}(B_{ii}).
$$
因为 $nB=I+J/(2n)+O(n^{-2})$ 且 $J_{ii}=0$，对大 $n$ 此式成立。用所引极限的 $\delta=1$，即得 (6)。等号由减小耦合后取限。这里的 $m$ 始终为颜色数除二取整，与重复次数无关。此条件未覆盖三维临界耦合的一般情形。
