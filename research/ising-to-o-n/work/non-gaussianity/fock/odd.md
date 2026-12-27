# 一阶磁响应与 Walsh 奇指标的概率窗

**研究推导，待复核。** 沿用[偶指标上的磁表](even.md)与[只变换一根轴](walsh.md#只变换一根轴)。在零面沿纵轴加非负磁窗，取半柱向量在零剂量的导数。其平方给奇指标一份概率。在此概率下，对窗内任意非负磁测试有一个逐点非负的线性预测。以下先作有限柱宽恒等式，再读 W 的极限。

## 偶指标与奇指标间的一步

用未经定标的 $s^e_i=r_i\sigma_i$，$r_i$ 由横向坐标 $u_i$ 决定。零面给非负磁窗
$$
              X_f=\sum_i f_i s_i^e,\qquad w_i=f_i r_i ,
$$
不全为零。在 Walsh 基中，乘 $X_f$ 是对称非负矩阵
$$
              L_{ST}=\sum_i w_i\mathbf1_{\{T=S\triangle\{i\}\}} .
$$
$a=\mathcal W\psi$ 是真空，$c=La$ 是半柱向量 $e^{tL}a$ 在零剂量的导数。二者分别在偶指标与奇指标严格正，另一类为零。令 $g=\|c\|_2^2=\langle X_f^2\rangle_{\rm cyl}$。以 $\lambda_0$ 记零面横向先验，指标用计数测度。记
$$
 d\mu=a_S^2\,d\lambda_0,\qquad d\eta=c_T^2\,d\lambda_0/g,\qquad
              dJ=a_S L_{ST}c_T\,d\lambda_0/g .
$$
在 $J$ 中保留同一张横向表。设
$$
      A(S)=(L^2a)_S/a_S,\qquad H(T)=(L^3a)_T/c_T .
$$
$J$ 在两侧的边缘分别为 $A\,d\mu/g,d\eta$。记给定 $T$ 后改变第 $i$ 个指标的概率为
$$
            p_i(T)=\frac{w_i a_{T\triangle\{i\}}}{c_T}.
$$
则
$$
 \boxed{\quad
   \mathbb E_J[A\mid T]=H(T),\qquad
   \mathbb E_\eta p_i p_j=
          \frac{f_i f_j}{g}\langle s_i^e s_j^e\rangle_{\rm cyl}.
       \quad}                                                       \tag{1}
$$
第一式是再作一次矩阵乘法。第二式由两次指标翻转的向量内积，等于物理乘法的内积。特别地，$p$ 是真实的随机概率窗，两枚条件独立样本恰有普通两端律。

把奇指标从零面上的窗延到任意正侧非负磁窗 $X_h$，令
$$
                N(h)=[X_h]_T/c_T .
$$
其中允许 $h$ 也支在零面。由非负核及对顶点作指标翻转，$N$ 是非负线性泛函，且
$$
     N(f)=1,\qquad
     \mathbb E_\eta N(h)=\langle X_f X_h\rangle_{\rm cyl}/g,\qquad
     \mathbb E_\eta N(h)N(k)
                   =\langle X_h\vartheta X_k\rangle_{\rm cyl}/g .
                                                                    \tag{2}
$$
这里奇指标上的内积保持等号，因为被测两向量都在纵向奇扇区。

## 每一对相邻记录

在 $J$ 几乎每处，有
$$
 \boxed{\qquad
       (L^{2k+1}a)_T/c_T
           \le (2k+1)\,(L^{2k}a)_S/a_S
            \qquad(k\ge0) .\qquad}                                 \tag{3}
$$
特别地 $A(S)\ge H(T)/3$，与 (1) 联立可知给定 $T$ 后的 $A(S)$ 不会低于自身均值的三分之一。这里没有给出反方向的逐份上界。

证明在固定 $u$ 下取
$$
                  F_S(z)=(e^{zL}a)_S,\qquad F_T(z)=(e^{zL}a)_T .
$$
$F_S$ 偶，$F_T$ 奇，系数非负，$F_S(0)=a_S,\ F'_T(0)=c_T$。有 $F_S(z)+b F_T(z)$ 在 $\Re z,\Re b>0$ 不消失。确实 $T=S\triangle\{i\}$ 时，半柱零面在插入 $\sigma_S$ 后再放 $1+b\sigma_i$，即使原已插入 $\sigma_i$ 也成立。按[零面实根性](walsh.md#每个偶指标上的实根性)的同样固定偏导和一次截取，另保留真实纵场 $z f$ 即得。取柱长极限后仍成立。单独两式在右半平面亦无零，因此
$$
       \frac{F_T(z)/c_T}{F_S(z)/a_S}
              = z\left(\omega_0+
                       \sum_{\ell}\frac{\omega_\ell}{1+\lambda_\ell z^2}\right),
       \qquad\omega_\ell\ge0,\qquad\omega_0+\sum_\ell\omega_\ell=1 .
                                                                    \tag{4}
$$
这里 $\lambda_\ell>0$，每个 $1+\lambda_\ell z^2$ 均整除 $F_S$。

给出 (4) 的细节。左侧的实部非负，否则能选 $\Re b>0$ 使上述两项和为零。记左侧为 $r(z)$，则 $\mathrm i r(-\mathrm i s)$ 是上半平面上的 Pick 函数，在实轴除离散实极点外实值解析。Herglotz 表示中的正测度由反演只支在极点。原点为零，奇性使非零原子在 $\pm d$ 等权，配在一起给 $s/(1-s^2/d^2)$ 的非负倍数。线性项的斜率非负，$r'(0)=1$ 给所有权之和。回到 $z$ 即得 (4)。极点来自 $F_S$ 的零点。此处 $F_S$ 是有限个实指数的线性组合，所有零点都在虚轴，按 Hadamard 分解配成对，
$$
                     F_S(z)/a_S=\prod_j(1+\xi_j z^2),
                     \qquad \xi_j>0,\quad\sum_j\xi_j<\infty .
$$
于是 $F_T(z)/(z c_T)$ 是完整乘积和从中去掉一个因子的各乘积的凸组合。每个偶次系数不超过原来完整乘积的系数，得 (3)。

## 两侧的条件生成函数

写 $U_S(z)=F_S(z)/a_S,\ V_T(z)=F_T(z)/(z c_T)$，原点由连续取值。矩阵乘法还给出
$$
 \mathbb E_J[V_T(z)\mid S]=\frac{U'_S(z)}{z A(S)},\qquad
 \mathbb E_J[U_S(z)\mid T]=V_T(z)+zV'_T(z).
$$
例如 $U'_S$ 的计算只需 $L e^{zL}a$。由 $J$ 的定义及 $A(S)>0$，这两式对全部复数成立。特别是 (4) 中各去因子的权给定 $S$ 后按 $T$ 平均，恰好是按 $\xi_j/\sum_k\xi_k$ 选一个因子；重根时只读同值因子的总权。因 $U'_S/(z A(S) U_S)$ 就是这份选择的分式和。

## 面窗极限

回到三维偶周期磁化率端点和 $3/2<\rho<2$ 的宽纪录。$f$ 取固定非负非零光滑平面窗，格点权改为 $R^{-2}\sqrt{2/g_R} f(i/R)$，先送柱宽再送格距。记 $G_0(x,y)=G((0,x)-(0,y))$。把 $p_i$ 放在 $i/R$，则任一弱聚点 $p$ 都是概率测度，且
$$
          \mathbb E_\eta[p(dx)p(dy)]
                =\frac{f(x)G_0(x,y)f(y)}{G_0(f,f)}\,dx\,dy .
                                                                    \tag{5}
$$
确实[普通增长 (1)](../twoplane/regular.md#结论)给面内两点核以 $C(|x-y|\vee R^{-1})^{-\rho}$ 上控，$\rho<2$ 正够去掉对角，故 (1) 传递。因而 $p$ 几乎处处无原子，且任意 $0<\delta<2-\rho$，其 $\delta$ 次 Riesz 能量有限。

假设 W 后，同一层任意固定数的磁窗矩趋向高斯矩。先在互异点读分离 Wick 式，去对角时用[标签配对](../../large-charge/labelexchange.md#多标签交换)对实磁矩取同一平面各号之和，逐边用上述可积核即可。于是写 $g_\infty=G_0(f,f)$，
$$
 \lim\mathbb E_\mu A=g_\infty,\qquad
 \lim\mathbb E_\mu A^2=3g_\infty^2,\qquad
 \lim\mathbb E_\eta H=3g_\infty,\qquad
 \lim\mathbb E_\eta H^2=15g_\infty^2 .
$$
这是格点矩的极限，用 (1) 与 $L=L^*$ 可直接核算。特别 $J$ 下的 $H$ 一致可积，而 (3) 只说明 $A$ 在 $J$ 下的下侧，未用这些式子断言 $\mu$ 下的 $A^2$ 一致可积。
