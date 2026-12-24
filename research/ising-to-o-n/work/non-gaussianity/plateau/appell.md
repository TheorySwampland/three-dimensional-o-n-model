# 六阶以内的振幅多项式对整盒外部的预测

**研究推导，待复核。** 在三维最近邻球面模型中，把[确定精度的振幅报告](../symmetric/projection.md)化为原图上六个固定阶的检验。每阶只需 Appell 多项式在整座真自旋盒外的投影，不需要其差分。对一张镜面已有[固定阶二次范数](../cascade/appell.md)，整盒外部的下述条件尚未证明。归约的关键是每分一层格盒就多留一份独立高斯噪声，合并低阶项时用这份噪声吸收边缘密度的全部所需导数。

## 充分条件

取 $N=3,4$ 在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的零场全格极限 $\mu$。将颜色分为维数 $d,e\in\{1,2\}$ 的两个非空块，$d+e=N$，记
$$
    q_i=|P_A s_i|^2-d/N,\qquad
    z_i=X_i+\mathrm iY_i,\qquad
    b_r=\langle z_0^2\bar z_{r e_1}^2\rangle^{1/2},
$$
其中 $X,Y$ 各取一块的一个实坐标。设二进 $R\to\infty$ 上有
$$
    b_l\le C_0 (R/l)^\rho b_R\qquad(1\le l\le R),
      \qquad 1<\rho\le1.01,\qquad V=R^3 b_R^2 .
$$

对任一边长 $s\le R$ 的格立方体 $B$，记 $\mathcal S_B$ 为**最外一层在内**的全部外部真自旋。取 $I_B\subset B$，各点离最外层至少 $h$，$1\le h\le s$。按原图、在 $I_B$ 上定义
$$
     \mathcal A_B(u)=\frac{\exp(\sum_i u_i q_i)}
                       {\mathbb E_\mu\exp(\sum_i u_i q_i)},\qquad
        A_{B,k}=\nabla^k\mathcal A_B(0).
$$
$\ell^2$ 对 $I_B^k$ 上全部有序元组取和，允许位置相同。假设存在 $P<\infty$，对每个 $k=1,\ldots,6$ 一致有
$$
   \boxed{\quad
     \left\|\left\|\mathbb E[A_{B,k}\mid\mathcal S_B]\right\|_{\ell^2}
                         \right\|_{7/k}
        \lesssim (s/h)^P
             \left(s^{3/2} b_R(R/s)^{\rho+1/40}\right)^k .
                           \quad}                                  \tag{1}
$$
则每一固定非零非负光滑紧支窗或有内点的盒指标，在这列尺度上的单色归一化四阶亏损有严格正下界。此处不假设 W。假设 (1) 也可只对下面所用的层级、格盒、间隙成立。由 Gibbs 条件只给出最外一层与给出 $\mathcal S_B$ 等价。

## 层级和有效精度

在边长 $s_0=c_*R$ 的根立方体中递归，$0<c_*\le1$ 固定为二的负整数次幂。基数取 $a=2^{100}$，每一步沿各轴均分为 $a$ 段。记
$$
       s_m=s_0 a^{-m},\qquad z_m=a^{-m},\qquad
       \lambda_m=2^m\tau/V,\qquad
       \alpha_m=\sqrt\tau\,z_m^{9/20},\qquad 0<\tau\le1 .
$$
选 $\kappa>0$ 充分小，使 $\kappa(P+2)<1/1000$。每级只保留离该级盒最外层至少
$$
                          h_m=\lceil c_0 s_m z_m^\kappa\rceil
$$
的点，到首次 $s_m z_m^\kappa\le 1$ 时停止分盒，这个末级不再删点。对大 $R$，到此仍可整分，因为末级边长至少为 $c(a,\kappa,c_*)R^{\kappa/(1+\kappa)}$。删去的总比例至多 $C\sum_{m} c_0 z_m^\kappa+o(1)$，故取 $c_0$ 足够小后保留根盒内至少一半位置。以下 $I_B$ 总是最终保留点与 $B$ 的交。

由 (1)，在第 $m$ 级有
$$
   \lambda_m^{k/2}
   \left\|\left\|\mathbb E[A_{B,k}\mid\mathcal S_B]\right\|_{\ell^2}
                   \right\|_{7/k}
                         \lesssim \alpha_m^k .                     \tag{2}
$$
确实 $3/2-\rho-1/40-1/200-\kappa P>9/20$。在末级甚至有 $\sqrt{\lambda_m s_m^3}\lesssim\alpha_m$，用 $b_R\gtrsim R^{-\rho}$、$s_m\le z_m^{-\kappa}$ 即可。所以这一层只用 $q_i$ 一致有界，(2) 无须假设。

## 低阶算子

对单盒 $B$ 和精度 $\lambda$，记 $f_B^\lambda(y)$ 为给定 $\mathcal S_B$ 后报告
$$
                 Y_i=\sqrt\lambda\,q_i+Z_i,\qquad i\in I_B
$$
的密度，$Z$ 是独立于原图的标准高斯向量。令 $p_B^\lambda=\mathbb E f_B^\lambda$ 为无条件边缘。用冒号表示所有标号求和的张量缩并，定义常系数微分算子
$$
   D_{B,k}^\lambda
      =\frac{(-\sqrt\lambda)^k}{k!}
           \mathbb E[A_{B,k}\mid\mathcal S_B]:\nabla_y^k,\qquad
   D_{B,0}^\lambda=1 .
$$
算子中的随机系数不随 $y$ 变化。定义
$$
  T_B=\sum_{k=0}^6 D_{B,k}^{\lambda_m}p_B^{\lambda_m},
       \qquad e_B=\mathbb E\|f_B^{\lambda_m}-T_B\|_1
$$
为有号近似及其平均绝对误差。密度的一次范数用 Lebesgue 测度。

对任一常张量 $A$ 和标准高斯密度 $\varphi$，有
$$
             \|A:\nabla^k\varphi\|_1\le\sqrt{k!}\,\|A\|_{\ell^2}.
$$
这是 Hermite 正交及 Cauchy。卷积平移的概率混合后仍然成立。因而用
$$
        \omega_B=\sum_{k=1}^6
           \|D_{B,k}^{\lambda_m}p_B^{\lambda_m}\|_1^{1/k}
$$
有 $\|\omega_B\|_7\lesssim\alpha_m$。在末级还直接有 $e_B\lesssim\alpha_m^7$。为见末式，把 $\varphi(y-\sqrt{\lambda_m}q)$ 及 $p_B^{\lambda_m}$ 中的平移按 $\sqrt{\lambda_m}$ 展开到总次数六。前者先给定外部取期望，与 $T_B$ 的这些系数完全相同，因 $\mathcal A_B$ 乘回分母即原指数。七次余项逐方向用积分型 Taylor 公式，导数的一次范数按上式支付。$D_{B,k}$ 已带 $k$ 次，故对 $p_B$ 只需展开到 $6-k$ 次。用 $\|q\|_2\le s_m^{3/2}$ 和 $A_{B,k}$ 的逐项固定界，总代价为 $C(\lambda_m s_m^3)^{7/2}$。

## 子盒合并

对非末级 $B$，记孩子为 $C$，用 $\lambda=\lambda_{m+1}$。给出所有孩子最外层及 $B$ 外真自旋以后，各孩子内层条件独立。凡只读一个孩子内层的函数，其条件均值就是给定 $\mathcal S_C$ 的条件均值。故
$$
      f_B^\lambda
               =\mathbb E\left[\prod_C f_C^\lambda
                                 \ \middle|\ \mathcal S_B\right] .
$$
置 $p_*=\prod_C p_C^\lambda$，定义
$$
       L_\ell=\sum_{\sum k_C=\ell}\prod_C D_{C,k_C}^\lambda,
                    \qquad M_\ell=\mathbb E L_\ell,\qquad 0\le\ell\le6 .
$$
以下常数可以依赖固定的 $a$。首先有
$$
   \boxed{\quad
   \mathbb E\left\|f_B^\lambda-
            \sum_{\ell=0}^6\mathbb E[L_\ell\mid\mathcal S_B]p_*
                       \right\|_1
                  \le 2\sum_C e_C+C_a\alpha_m^7 .
                               \quad}                               \tag{3}
$$
证明时在给定孩子最外层的乘积中令 $\omega=\max_C\omega_C$。有 $\|\omega\|_7\lesssim_a\alpha_m$。在 $\omega$ 小于充分小的固定 $c_a>0$ 时，$\prod_C(1+\sum_{k=1}^6\omega^k)\le2$。逐个把 $f_C^\lambda$ 换成 $T_C$，用其它真密度的一次范数为一，误差至多 $2\sum_C\|f_C^\lambda-T_C\|_1$。总次数大于六的项合计一次范数至多 $C_a\omega^7$。

在 $\omega\ge c_a$ 时直接将真乘积和总次数至多六的和式各取一次范数，和至多 $1+C_a\sum_{\ell=0}^6\omega^\ell\lesssim_a\omega^7$。最后给定 $\mathcal S_B$ 投影并取均值即得 (3)。特别对 $0\le j\le6$，
$$
       \left\|p_B^\lambda-\sum_{\ell=0}^{6-j} M_\ell p_*\right\|_1
                \le 2\sum_C e_C+C_a\alpha_m^{7-j}.                 \tag{4}
$$
这是再作一次无条件平均，另去掉的少数项用 $\mathbb E\omega^\ell$。

现在合并所有低阶项。逐次数有算子恒等式
$$
     \boxed{\qquad
         \mathbb E[L_\ell\mid\mathcal S_B]
                     =\sum_{j=0}^\ell D_{B,j}^\lambda M_{\ell-j}.
                       \qquad}                                     \tag{5}
$$
取变量 $u=(u_i)_{i\in I_B}$，在每个孩子上限制为 $u_C$。条件独立给出
$$
   \mathbb E\!\left[
          \prod_C \mathbb E[\mathcal A_C(u_C)\mid\mathcal S_C]
                           \ \middle|\ \mathcal S_B\right]
       =\mathbb E[\mathcal A_B(u)\mid\mathcal S_B]\,
           \frac{\mathbb E e^{u\cdot q_{I_B}}}
                {\prod_C\mathbb E e^{u_C\cdot q_{I_C}}}.
$$
右端最后一项也等于左侧的无条件平均。把每个 $u_i$ 形式地换成 $-\sqrt\lambda\,\partial_{y_i}$，取 $\ell$ 次部分即得 (5)。因此父盒的边缘密度在每一阶都由同一组孩子项恢复。

## 每级补一份噪声

记 $\mathcal C$ 为将输入 $y$ 变成 $(y+Z')/\sqrt2$ 的概率核，$Z'$ 是独立标准高斯。对密度有 $\mathcal C f_B^\lambda=f_B^{\lambda/2}$，无条件边缘也一样，且
$$
      \mathcal C D_{B,j}^\lambda
                      =D_{B,j}^{\lambda/2}\mathcal C.
$$
对任意确定的可积有号密度 $g$，
$$
  \mathbb E\|D_{B,j}^{\lambda/2}\mathcal C g\|_1
      \le C_j\lambda^{j/2}
          \mathbb E\left\|\mathbb E[A_{B,j}\mid\mathcal S_B]\right\|_{\ell^2}
                     \|g\|_1
      \le C_j'\alpha_m^j\|g\|_1 .
                                                                    \tag{6}
$$
确实核的方差是 $1/2$，按 Hermite 界只在 $j$ 次导数上多付 $2^{j/2}$。$j=0$ 时常数取一。

对 (3) 的近似施加 $\mathcal C$，用 (5) 得
$$
          \sum_{j=0}^6 D_{B,j}^{\lambda_m}\mathcal C
                         \left(\sum_{\ell=0}^{6-j} M_\ell p_*\right).
$$
在第 $j$ 项中将括号内替换为 $p_B^\lambda$，用 (4)、(6) 即可。因 $\lambda/2=\lambda_m$，替换完正是 $T_B$。取 $\tau$ 足够小，$\sum_{j=1}^6 C'_j\alpha_m^j\le1$，得
$$
                          e_B\le 6\sum_C e_C+C_a\alpha_m^7 .
$$

现在 $6a^3a^{-63/20}<1$。由末级起逐级归纳，$e_B\lesssim\alpha_m^7$。用 $\|\omega_B\|_7\lesssim\alpha_m$ 控制 $T_B$ 的正次数项，到根盒 $B_0$ 得到
$$
   \boxed{\quad
      \mathbb E\|f_{B_0}^{\tau/V}-p_{B_0}^{\tau/V}\|_1
                                     \lesssim\sqrt\tau .
                                \quad}                             \tag{7}
$$
这一步只用了原图的 Gibbs 条件、(1) 及有界性，颜色分块、角图关联都还没有使用。

## 磁端的矛盾

取[磁端留在同一侧的构造](../discovery/front.md#把两枚磁端留在同一侧)。在该文的测量区域中取边长为固定二进比例 $c_*R$ 的小立方体为 $B_0$，在空带另一侧取非负盒磁窗 $f$，归一到 $\mathbb E X_f^2=1$。有
$$
   h_i'=\tfrac{de}{4N}\mathbb E[z_i^2\bar z_f^2]\gtrsim b_R,
                 \qquad i\in B_0 .
$$
令 $I=I_{B_0}$，$H_0=\sum_{i\in I}q_i$，$H=H_0/\|H_0\|_2$，$J=X_f^2-Y_f^2$。由二荷轴值求和，$\|H_0\|_2\lesssim R^3 b_R$。下界用与 $X_f^2$ 的协方差及 $|I|\gtrsim R^3$ 即得。故以 $H$ 的系数为 $w_i$ 时，
$$
             \sum_i w_i h_i'\gtrsim1,\qquad
            r_i=|I|w_i^2\asymp1/V .
$$

根盒的报告对每点的精度 $t r_i=\tau/V$，即 $t\asymp\tau$。若沿某子列磁亏损趋零，对任意充分小的固定 $\tau>0$，[单次报告下界 (1)](../symmetric/projection.md#单次报告)给出
$$
       \liminf \|\mathbb E[J\mid Y_I]\|_2\gtrsim1 .
$$
这里可直接用真实磁平方差，因为给定振幅后报告与角图独立。所引有限图不等式先在每个固定 $R$ 上取热力学极限即可。报告密度为有界信号的高斯混合，有限维条件矩积分由高斯尾及局部弱收敛传递。

另一方面 $J$ 对 $\mathcal S_{B_0}$ 可测，均值零，任意固定阶矩一致有界。用 (7) 及密度距离至多二，
$$
      \|\mathbb E[J\mid Y_I]\|_1
          \le \mathbb E\left[|J|
                \|f_{B_0}^{\tau/V}-p_{B_0}^{\tau/V}\|_1\right]
                           \lesssim \tau^{1/4}.
$$
用四阶矩插值得二阶范数至多 $C\tau^{1/12}$，矛盾。故所构造磁窗的亏损有正下界。要对任意所说的固定形状取窗，按[同侧两端末段](../discovery/front.md#逐面测量)先缩到固定二进比例，让构造的磁盒落在给定窗有正下界之处，再用[正子窗比较](../spur/mixed.md#受控子窗)。固定倍缩小后 (1) 只改变固定常数，也可一直保留原 $R$，把构造中 $c_*$ 取小。

## 条件的范围

证明只要求下列三项都成立。

* 每个孩子的被测位置在给出该孩子所用的资料以后有确定条件律。存在一份共同资料含各孩子资料和父盒资料，进一步给出这份共同资料时各孩子的被测向量条件独立，且各自的条件律保持不变。
* 根盒资料使报告与另一侧磁窗条件独立，或直接包含这份磁窗。
* 被测位置仍占正比例，且 (2) 成立，末层有 $\sqrt{\lambda_m |I_B|}\lesssim\alpha_m$。

因此分隔层可以改变形状，也可以换用有这三条性质的其它分隔资料。尚不能只用一张面作每个孩子的分隔资料，因它一般不能同时隔开所有其它孩子。[单面 Appell 界](../cascade/appell.md#结论)即使在高次范数上也补齐，仍需处理这一几何差异。

六阶来自三维中 $7(1/2)>3$ 的严格不等式。更一般地，若 $K$ 固定，(2) 取到 $k=K$，外层矩为 $(K+1)/k$，$\alpha_m=\sqrt\tau z_m^\gamma$，则只需 $6a^{3-(K+1)\gamma}<1$，同一论证仍给 (7)。
