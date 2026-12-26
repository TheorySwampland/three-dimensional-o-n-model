# 稀疏表增压中只保留实际磁化

在[确定稀疏表](distinct.md)的同一假设和记号下，令
$$
          A=\frac1{N a_R}\sum_{i\in S}m_i(h).
$$
允许现在的 $h\ge0$ 任意，甚至与点表重叠。以下为研究推导，待复核。

## 无曲率项的增压

设 $d>q=2\Delta$，固定 $\omega>0$ 充分小，取不超过[单端及双端折扣](reflection.md)所许的指数且 $6\omega<d-q$。对一切 $0\le t\le C R^3$、$z=t/(N a_R)$，
$$
 \boxed{\qquad
     \log\mathbb E_h e^{z\sum_{i\in S}X_i} -|S|\log I_0(z)
                \le t A+C t^{2/(1+\omega)}.
 \qquad}                                                           \tag{1}
$$
特别在零场时 $A=0$，无须任何曲率上界。若 $z\le c_0$，有
$$
   \log\mathbb E_h\prod_{i\in S}(1+z X_i)
                   \le 2t A+C t^{2/(1+\omega)}.                     \tag{2}
$$
因而在 $N a_R^2\ge c$、$1\le k\le N R^{-\eta}$ 的范围，$\eta>0$ 固定，[互异磁矩 (4)](distinct.md#结论)的 $T^{\theta k}$ 可换成 $A^k$。$\omega$ 可依 $\eta$ 缩小。

**证明。** 按[扣去单点配分](distinct.md#单点配分先扣掉)的式 (6)，在第 $i$ 点只须控制无背景时来自其余稀疏源的磁化。增边到全格，再用[式 (7)](distinct.md#单点配分先扣掉)时，改加支在大立方盒 $Q$ 的常值场
$$
                  w=b/(R^3a_R),\qquad b=t^{1/(1+\omega)}
$$
其中 $Q$ 边长为固定倍数的 $R$，含每个 $i\in S$ 的 $40\operatorname{diam}(S)$ 邻域。$t\le1$ 时单独用零场核即可。其余情形 $1<b\le C'R^3$。由[磁窗的单端增压 (1)](../arm/power.md#结果)与 Ward，
$$
   m_i(w\mathbf1_Q)=w |Q| K_{w\mathbf1_Q}(i,f_Q)
                                      \le C a_R b^{1-\omega}.
$$
取 $q<q'<d-6\omega$，则[局部双端折扣 (2)](reflection.md#单端点与双端点)及距离计数给出
$$
 \begin{aligned}
   \sum_{j\in S\setminus i} K_{w\mathbf1_Q}(i,j)
     &\le C N a_R^2
       \sum_{l\ {\rm 二进},\,1\le l\le C R}
             (l/R)^{d-q'} (1+b(l/R)^3)^{-2\omega}\\
     &\le C' N a_R^2 b^{-2\omega}.
 \end{aligned}
$$
原场 $h$ 的磁化只进入该文 (6) 的第一项。积分如前得到
$$
       t A+C(t b^{1-\omega}+t^2 b^{-2\omega})
                       =t A+2C t^{2/(1+\omega)}.
$$
$t\le1$ 时的 $C t^2$ 也符合 (1)。一次谐波比较及非负系数提取同[确定表](distinct.md#提取磁矩)，得 (2) 及所述后果。

## 任意权与有界局部函数

(1) 还可把每个 $X_i$ 换成 $v_iX_i$，$v_i\ge0$ 且 $\sum_{i\in S}v_i^2\le N$，将对角项换成 $\sum_i\log I_0(zv_i)$，$A$ 换成加权平均 $\sum_i v_i m_i(h)/(N a_R)$。因为上面的首项用 $\sum_i v_i\le N$，末项只须以最大行和控制加权二次型。由此得到
$$
   \left\|\frac1{N a_R}\sum_{i\in S} v_i X_i\right\|_{p,0}
        \le C\left(p^{(1-\omega)/2}
                   +\sqrt{\frac{p}{N a_R^2}}\right),
                                       \qquad p\ge2 .               \tag{3}
$$
这里甚至可用任意实权。对角项用 $\log I_0(x)\le x^2/4$。对 $t>C R^3$，绝对上界 $t/a_R\le C't^{2/(1+\omega)}$ 可直接接续，必要时缩小 $\omega$。由指数 Markov 或在 $p$ 阶取 $t$ 为 $p^{(1+\omega)/2}$ 与 $\sqrt{p N a_R^2}$ 的较小者即可。有号权在偶矩上取绝对值，任意实 $p$ 上取下一个偶数。

在[横向比较 (2)](transverse.md#直接比较)的有限盒图内，若 $h$ 有固定上界且各 $f_i$ 是半径 $r$ 盒内满足 $|f_i|\le v_i$ 的任意可测函数，则
$$
   \left\|\frac1{N a_R}\sum_{i\in S}(f_i-\mathbb E_h f_i)\right\|_{p,h}
       \le e^{C(1+r)^2}
          \left(p^{(1-\omega)/2}+\sqrt{\frac{p}{N a_R^2}}\right).
$$
先用横向比较并放到零场，再用 (3)。允许任意背景，且不要求 $\sum_i m_i(h)$ 有上界。附加的平方根正是无法删除的单点噪声量级，例如 $N=1$ 时必须保留。
