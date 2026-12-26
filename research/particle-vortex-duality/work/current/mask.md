# 在稀疏孔附近压平格梯度

**研究推导，待复核。** 这是[相位积分](mixing.md)所用的随机几何估计。后面在固定的粗格距上处理任意大体积。坏盒概率只要求对给定各盒有联合上界，不使用遍历定理。

## 两个格子

粗格步长 $a=d5^{-h}$，$g=e\sqrt a$，$d,e>0$ 固定。将周期粗格分成物理边长 $d$ 的半开盒，每边 $n_0=5^h$ 个格步。盒格按周期最大范数记距离 $d_\square$，$b(x)$ 记格点 $x$ 所属盒，键和面按起点取盒。$D$ 表不除格距的外差分，$\nabla$ 为逐分量普通差分。给定一组随机坏盒 $S$，假设
$$
                \Pr(E\subset S)\le p_g^{|E|},\qquad
                     p_g=O_m(g^m)\quad(m>0) .                       \tag{1}
$$
$E$ 取任意指定的不同盒。用 $o_{\rm pow}(1)$ 表任意预先指定的幂次界 $C_m g^m$，常数对环面一致。

取固定整数 $D_1\ge1$，在 $S$ 上将距离不超过 $R_*=10(D_1+4)$ 的盒相连，记分量为 $C$。以 $U_C$ 表所有距 $C$ 不超过 $D_1$ 的盒的并。不同的 $U_C$ 互离。给定确定实站表 $\lambda_0$，$u_0=D\lambda_0$ 一致有界。每个分量在一个所属盒内指定一个格点 $x_C$，只读 $S$，按固定字典序选择即可。令
$$
       \lambda(x)=
          \begin{cases}
              \lambda_0(x_C)& b(x)\in U_C,\\
              \lambda_0(x)&\text{其余},
          \end{cases}
        \qquad u=D\lambda,\qquad b_0=u-u_0 .                        \tag{2}
$$
式中 $b(x)\in U_C$ 指该点所在盒被包括在内。$\lambda$ 可在不同孔内取不同常数。在 $U_C$ 内部键上 $u=0$。若存在绕环面的分量，仍按周期距离及给定的单值 $\lambda_0$ 作 (2)。

## 逐点和全空间误差

对每个固定 $p\ge1$，有
$$
 \begin{aligned}
    \sup_x\mathbb E\big(|b_0(x)|^p+|\nabla b_0(x)|^p\big)
                                             &=o_{\rm pow}(1),\\
    \mathbb E\sum_x\big(|b_0(x)|^p+|\nabla b_0(x)|^p\big)
                              &\le o_{\rm pow}(1)\#\operatorname{supp}u_0 .
 \end{aligned}                                                       \tag{3}
$$
逐点 $\lambda-\lambda_0$ 至多为 $C n_0 k\|u_0\|_\infty$，$k$ 是所在扩大分量的原坏盒数。由 (1)，某个指定盒属于一份大小 $k$ 的扩大分量的概率至多 $C_*^k p_g^k$，因为任选到该盒有界距离的首个坏盒，再沿生成树往返枚举。每个 $u$ 或 $\nabla u$ 至多涉及固定个格点。求和后有第一式。若 $\lambda-\lambda_0$ 在某个扩大分量内非零，从该处到 $x_C$ 的长度至多 $C n_0 k$ 的格路必遇见 $u_0$ 非零的键。对每一此类键，候选首盒至多 $C k^3$ 个。每个分量影响 $O(n_0^3 k)$ 个位置。将概率界再乘这些因子求和即得第二式，因为 $n_0=d e^2/g^2$。证中只用了 $u_0$ 的上界，允许 $\lambda_0$ 的振幅随观测半径增大。

## 在长波测试中的用法

固定实光滑紧支标量 $f$ 和方向 $i$，$L\ge1$ 任意，$r=a/L$。在支撑以外有固定比例余地的充分大环面取
$$
       \lambda_0(x)=x_i\zeta(rx),\qquad
       w^0_{x,j}=\sqrt r\, f(rx)\mathbf1_{j=i},\qquad
       w_{x,j}=\sqrt r\, f(rx)u_{x,j}.
$$
$\zeta$ 为一份紧支光滑截断，在 $\operatorname{supp}f$ 的固定邻域恒一。先按整数代表读取，截断后延为周期表。因此 $u_0$ 一致有界，$\|\nabla u_0\|_\infty\le C_f r$，它的支撑至多 $C_f r^{-3}$ 个键，且 $w^0=\sqrt r\, f(r\,\cdot)u_0$。记 $v^0=Dw^0$，则
$$
 \begin{aligned}
    &\mathbb E\|Dw-v^0\|_2^2=o_{\rm pow}(1),\qquad
                      \sup_x\mathbb E|(Dw)_x|^p\le C_{f,p} r^{3p/2},\\
    &\mathbb E\big|(w,H_s w)-(w^0,H_s w^0)\big|=o_{\rm pow}(1).
 \end{aligned}                                                       \tag{4}
$$
因为 $D u=D u_0=0$，外差分中只剩 $f$ 的差，至多 $C_f r$，故第一行用 (3)。第二行由[纯角能量的统一上界](heavy.md#纯角能量的长波归一)及极化。特别首行对任意大的 $L$ 仍有效，不会出现 $L^2$ 乘一个很小常数的体积损失。

令 $\mu=\sqrt B\,g$，$B\ge1$。若一批非负量 $T_x$ 有 $\sup_x\mathbb E T_x^2\le C$，不要求它们独立于 $S$，则
$$
           \mathbb E\sum_x
               (|u_x|^2+\mu^{-2}|\nabla u_x|^2)(1+T_x)
                       \le C_f' r^{-3} .                             \tag{5}
$$
确定部分用 $r\le a\le\mu$。随机改动部分可在 (3) 的计数中对每个候选分量以 Cauchy–Schwarz 乘入 $T_x$，把 $p_g$ 换成 $\sqrt{p_g}$ 仍足以支付全部幂次。故 (5) 的常数不依赖 $B$。取 $T_x$ 为粗标量模方的固定指数卷积时，可直接使用[正半轴块界 (1)](../guard/half.md#结论)。

最后若有以粗键为指标的随机矩阵 $K$，对每个 $j>0$ 满足
$$
       \mathbb E|u_b u_{b'} K_{bb'}|
           \le C_j g^j e^{-c\,d_\square(b,b')},
$$
则以 $f_r(x)=f(rx)$ 记起点乘法，有
$$
       \mathbb E\big|K(f_r u,f_r u)-K(u,f_r^2u)\big|
                         \le o_{\rm pow}(1) r^{-1}                  \tag{6}
$$
对实对称型成立。将差对称化，取 $\tfrac12(f_r(x)-f_r(y))^2$。至少一个起点落在测试支撑内。该因子至多 $C r^2 n_0^2(1+d_\square(x,y))^2$，每盒键数 $3n_0^3$，故损失仅一个固定 $g^{-1}$ 多项式。这条估计将用于[相位协方差 (3)](mixing.md#几何和假设)，其中随机权取 $u_b u_{b'}$，由 (3) 的逐点四次界可用。
