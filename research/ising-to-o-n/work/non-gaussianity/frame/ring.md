# 小剂量锥壳的首铃概率和迹的费用

**研究推导，待复核。** 这里只在[宽纪录的磁核](narrow.md#壳的归一与二阶计算)上工作。用 $U(x)=\alpha G(x)$ 作从零出发的[各向同性过程](../growth/cone.md#常数项与首个时间标记)的势核，允许常数死亡，寿命记作 $\partial$。$G$ 是三维正 Yukawa 混合，$G(e_1)=1$，$G(r)\le C r^{-\rho}$ 于 $0<r\le1$，$3/2<\rho<2$。给定非负光滑概率密度 $\varphi$ 紧支于 $1<|x|<2$ 内的一座开锥。可绕原点任意转动 $\varphi$。

取连续 $k$ 个二进半径，从固定的 $r_0\le 1/4$ 向内。选 $\rho<\sigma<2$，保留其中满足
$$
         G(2^{-a}r)\le 2^{a\sigma} G(r)\quad(a=0,1,\ldots)
$$
的半径。按从小到大重排成 $r_1',\dots,r_n'$。有 $n\ge c k-C_0$，见[合格壳的数目](narrow.md#壳的归一与二阶计算)。记
$$
    w_i(x)=\frac{(r_i')^{-3}\varphi(x/r_i')}
                   {\int U(r_i' z)\varphi(z)\,dz},\qquad
          v=\sum_{i=1}^n w_i,\qquad K=\sqrt v\,U\sqrt v .
$$
$K$ 为 $L^2(dx)$ 上的正算子，$U$ 用作卷积。以 $t v$ 为响铃率，首铃时间为 $\tau$，没有响铃时记 $\tau=\infty$。给出在 $|x|\le2r_0$ Lipschitz 的实函数 $H$。有与 $k$ 无关的常数 $t_0>0,C$，在 $0<t<t_0$ 时
$$
 \boxed{\begin{aligned}
   \|K\|_{\mathrm{op}}&\le C,\qquad \operatorname{tr}(K^3)\le C n ,\\
   |H(0)-\mathbb E_0[H(Z_\tau);\ \tau<\partial]|
       &\le C \|H\|_{\mathrm{Lip}}\exp[-(t-Ct^2)n] .
 \end{aligned}}                                                     \tag{1}
$$
范数含上确界。因而对任一固定整数 $d\ge3$，将第二行左边乘
$\det(I-(tK)^d)^{-1/2}$，仍有同型上界。其对数附加费用至多 $C_d n t^d$。

## 壳算子

以下暂写 $r_i=r_i'$。有
$$
     \int w_i\asymp 1/U(r_i),\qquad
       \|w_i\|_\infty\lesssim 1/(r_i^3 U(r_i)).
$$
确实 $rU(r)$ 对数凸，用 $U(r_i/2)\lesssim U(r_i)$ 得 $U(2r_i)\gtrsim U(r_i)$。把 $K$ 在各壳上分块，写 $K_{ij}=\sqrt{w_i}U\sqrt{w_j}$。则
$$
             \|K_{ij}\|_{\mathfrak S_3}\le C 2^{-|i-j|/2}.           \tag{2}
$$
若 $i<j$，两支撑间距至少 $c_\varphi r_j$，核至多 $C U(r_j)$。故二阶 Schatten 范数至多 $C\sqrt{U(r_j)/U(r_i)}\le C\sqrt{r_i/r_j}$。在同壳按距离 $a r_i$ 分二进档，$0<a\le4$。每档的算子范数由行和至多为 $C a^{3-\sigma}$，二阶范数平方至多为 $C a^{3-2\sigma}$。因 $6-3\sigma>0$，两者相乘开三次根再求和即得 (2)。

对块指标用行和，又由迹的 Hölder 不等式对 $K_{ij}K_{jl}K_{li}$ 用 (2)，得 (1) 第一行。于是 $t\|K\|_{\rm op}\le1/2$ 时，按非负特征值计算
$$
       -\tfrac12\log\det(I-(tK)^d)
              \le t^d\|K\|_{\rm op}^{d-3}\operatorname{tr}(K^3).
                                                                    \tag{3}
$$

## 以首铃所在的壳计数

设 $\lambda_i(dx)$ 是首铃位置在第 $i$ 壳的子概率，质量 $p_i$。每壳都有 $\int U w_i=1$。按首次响铃后重启，将所有该壳铃声的期望数分解，得到
$$
            p_i=t-t\sum_j\int (U*w_i)(y)\,\lambda_j(dy).
$$
给定 $y\in\operatorname{supp}w_j$，
$$
        \left|(U*w_i)(y)-\mathbf1_{\{j<i\}}\right|
                              \le C 2^{-|i-j|}.                     \tag{4}
$$
$j<i$ 时在 $c_\varphi r_i$ 以外有 $|U'|\le C U(r_i)/r_i$，由正质量混合及合格性，对 $y$ 作一次差分即可。$j>i$ 时直接用 $U(r_j)/U(r_i)\le r_i/r_j$。同壳按前述行和。

令 $S_i=1-\sum_{l\le i}p_l$，$S_0=1$，并取 $1<a\le3/2$。用 (4) 乘 $a^i$，只对前 $j$ 壳求和，$M_j=\sum_{i\le j}a^i p_i$ 满足
$$
 \begin{aligned}
      (1+C_1t)M_j+C_1t a^j S_j
                            &\ge at\sum_{i=1}^j a^{i-1} S_{i-1},\\
      M_j+a^j S_j &= 1+(a-1)\sum_{i=1}^j a^{i-1} S_{i-1}.
 \end{aligned}
$$
第一行用了 $\sum_{i\le j}a^i 2^{-|i-l|}\le C a^{\min(j,l)}$ 及 $\sum_{l>j}p_l\le S_j$。第二行是分部求和。取 $a=1+t-C_2t^2$，$C_2$ 足够大使 $(a-1)(1+C_1t)\le at$，两行合并得 $a^j S_j\le1+C_1t$。于是
$$
 \begin{aligned}
  |H(0)-\mathbb E_0[H(Z_\tau);\ \tau<\partial]|
   &\le \|H\|_{\mathrm{Lip}}\big(S_n+2\sum_{i=1}^n r_i p_i\big)\\
   &\le C\|H\|_{\mathrm{Lip}} a^{-n}.
 \end{aligned}
$$
末步用 $r_i\le r_0\,2^{i-n}$ 和 $p_i\le S_{i-1}$。这就证明 (1)。
