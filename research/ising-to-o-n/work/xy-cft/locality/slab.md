# 在真实二点范数中按随机平面切开有号窗

**研究推导，待复核。** 取 $0<s<1$、$\mathcal H=\dot H^{-s}(\mathbb R^3)$。可逐分量使用。在三维磁场二点为 $|x-y|^{-2\Delta}$、$1/2<\Delta<3/2$ 时，取 $s=3/2-\Delta$ 即为真实二点范数，差固定常数。设 $n$ 在 $\mathbb S^2$ 上按均匀概率取值。令 $\psi\in C_c^\infty(\mathbb R)$，$0<\lambda<1/2$。则
$$
         \boxed{\quad
          \left(E_n\left\|
             \psi\left(\frac{n\cdot x}{\lambda |x|}\right) f(x)
                        \right\|_{\mathcal H}^2\right)^{1/2}
                   \le C_b\lambda^b\|f\|_{\mathcal H},\qquad
                 0<b<\min(1/2,1-s).
                \quad}                                              \tag{1}
$$
平面可过任意固定点，坐标相应平移。若 $s\ne1/2$ 还可取上端点。因而对每个固定 $f\in\mathcal H$，可在几乎每个方向分成支在两张闭半空间内的 $f_{n,+},f_{n,-}$，满足
$$
        f=f_{n,+}+f_{n,-},\qquad
                E_n\|f_{n,\pm}\|_{\mathcal H}^2\le C\|f\|_{\mathcal H}^2.
                                                                    \tag{2}
$$
对光滑窗这就是普通的半空间截断。一般分布窗由角向光滑逼近在 $L^2(dn;\mathcal H)$ 中取极限，分割也与角向逼近核无关。没有声称指定方向的半空间截断是有界算子。

## 一个薄角带的正阶范数

令 $M_n(x)=\psi(n\cdot x/(\lambda |x|))$。对 $v\in\dot H^s$ 证明
$$
    \|M_n v\|_{\dot H^s}^2
          \le C\left[1+
          \begin{cases}
              1,&s<1/2,\\
              \log(2/\lambda),&s=1/2,\\
              \lambda^{1-2s},&s>1/2
          \end{cases}\right]\|v\|_{\dot H^s}^2 .                    \tag{3}
$$
按[正阶差分平方积分](covariant.md#实变形的二点范数)，除去 $C\|v\|_{\dot H^s}^2$，只需估计
$$
        C\lambda^{-2s}\int_{\operatorname{supp} M_n}
                                       |x|^{-2s}|v(x)|^2\,dx .
$$
事实上若两点都在支撑外则乘积差为零，若至少有一点 $x$ 在支撑内，把差写成 $M_n(y)(v(x)-v(y))+(M_n(x)-M_n(y))v(x)$。用
$|M_n(x)-M_n(y)|\le C\min(1,|x-y|/(\lambda|x|))$
并对 $y$ 积分即可。

在 $R\le|x|\le2R$ 内薄角带 $E$ 落在半径 $2R$、厚 $C\lambda R$ 的平板中。由
$$
        \int_E |u|^2
           \le C_s\sup_x\left(\int_E |x-y|^{2s-3}\,dy\right)
                                                 \|u\|_{\dot H^s}^2
$$
可控其代价。此式取 $\mathbf1_E|\nabla|^{-s}$ 乘伴随，按 Riesz 核的行和估计即得。令 $h=\lambda R$。括号中的积分至多
$$
                 C_s\left(h^{2s}
                                 +h\int_h^{8R} t^{2s-2}\,dt\right).
$$
在距离 $h$ 以内直接按球算，其外每个二进壳至多有 $C h t^2$ 的体积，距离大于 $8R$ 的余部用总体积。

在各二进档上取截断 $\eta_R$，支于 $R/2<|x|<4R$，在该档等于一。将上述不等式用于 $u=\eta_R v$。有
$$
                         \sum_R\|\eta_R v\|_{\dot H^s}^2
                                          \le C_s\|v\|_{\dot H^s}^2 .
$$
确实，各片有界重叠，
$\sum_R|\eta_R(x)-\eta_R(y)|^2\le C\min(1,|x-y|^2/|x|^2)$。
新增的差分积分只须控制 $\int |v|^2|x|^{-2s}$，由[分锥乘法中的吸收证明](cell.md#远处的任意有号磁窗)即可。于是逐档乘 $(\lambda R)^{-2s}$ 再求和给出 (3)。

## 平均法向

对任意 $x,y\ne0$，有 $M_n(x)$ 或 $M_n(y)$ 非零的方向集测度至多 $C\lambda$。因此对任意可测族 $v_n\in\dot H^s$，
$$
   \left|E_n\big[M_n(x)v_n(x)-M_n(y)v_n(y)\big]\right|^2
               \le C\lambda E_n|M_n(x)v_n(x)-M_n(y)v_n(y)|^2 .
$$
按正阶差分积分和 (3)，
$$
                \|E_n M_n v_n\|_{\dot H^s}^2
                        \le C_b\lambda^{2b}E_n\|v_n\|_{\dot H^s}^2 .
$$
先取有限简单光滑族再稠密延拓，按对偶得到 (1)。特别可把方向限制在任一固定正测度的可测集上，归一化时右端只再乘测度的逆平方根。

取光滑阶跃函数 $\theta$，在 $t\le-1$ 时为零、$t\ge1$ 时为一。以
$\theta(n\cdot x/(\lambda |x|))$
沿二进 $\lambda$ 趋零，首项由[光滑分锥界](cell.md#远处的任意有号磁窗)控制，相邻差满足 (1)，所以在 $L^2(dn;\mathcal H)$ 中收敛。另一半用 $1-\theta$，得到 (2)。不同核之间的差同样满足 (1)，每侧的分布支撑由相应开半空间中的测试直接识别。

若 $f$ 支在 $|x|\ge R$，还可将外面的两份软截断取为分别支在 $n\cdot x\ge\lambda R$、$n\cdot x\le-\lambda R$，中间舍去部分的均方根范数代价仍至多 $C_b\lambda^b\|f\|_{\mathcal H}$。只须用 $\theta(n\cdot x/(\lambda |x|)-2)$ 及其反向，剩余恰是一枚紧支光滑薄角带。这给出有正厚度留白的分割。
