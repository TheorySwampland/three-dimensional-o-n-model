# 真实磁化率温导数的正中心和四次亏损

研究推导，待复核。取三维最近邻偶周期立方图，任意固定 $N\ge2$，全程零场。用[两个独立端窗的同号亏损](../doubling/twin.md#结论)，但在局部探针中先消掉一个端点。得到的温度导数是原模型的导数，中心项有严格正号。

记 $V$ 为体积，$0,j$ 是一对近邻，$K=6\beta>0$，$X=\chi_L$ 为点积磁化率，$g=\langle s_0\cdot s_j\rangle$，$z_i=s_i^1+\mathrm i s_i^2,\ S=\sum_i z_i$。置
$$
 \begin{gathered}
   c=2X/N=\langle z_0\bar S\rangle,\qquad
   m=\langle z_0^2\bar S^2\rangle,\qquad
   n=\langle z_0 z_j\bar S^2\rangle,\\
   W=\frac{2(Vc)^2-\langle |S|^4\rangle}{V},
   \qquad \mathcal W=\frac{8W}{N(N+2)c^3}.
 \end{gathered}
$$
定义两个取自普通二点的数
$$
   a=1-\frac{N(1-1/X)}{K},\qquad
   b=g+\frac{N-2}{4}(g-a),\qquad
   d=g+\frac N2(g-a).
$$
再记
$$
    \lambda=\frac{N-2}{2N},\qquad
        r=1-\lambda m/c^2,\qquad
        \ell=1-b-\lambda(n-bm)/c^2 .
$$

## 结论

全部量均有原周期图的读法，且
$$
 \boxed{\qquad
    \left(\frac{X'}{3X^2}-\ell\right)^2
                \le (d-b^2)(\mathcal W-r^2),
      \quad d\ge b^2,\qquad \mathcal W\ge r^2 .
       \qquad}                                                      \tag{1}
$$
这里 $X'=dX/d\beta$。中心有以下范围，
$$
     \boxed{\qquad
             \frac{1-g}{N-1}\le\ell\le 1-b,\qquad
              \frac4{N+2}\le r\le1 .
          \qquad}                                                   \tag{2}
$$
特别在任意固定正紧逆温区间上，$\ell$ 一致离开零，因单点有限能量使 $1-g$ 一致离开零。只要 $\mathcal W$ 一致有界，(1) 就给 $1/X$ 的一致斜率界。若
$$
             \sqrt{(d-b^2)(\mathcal W-r^2)}
                     \le(1-\epsilon)(1-g)/(N-1)
$$
则 $X'\ge 3\epsilon (1-g) X^2/(N-1)$。反之若 $X'\le0$，(1)–(2) 强迫 $d>b^2$ 和
$$
              \mathcal W\ge r^2+
                   \frac{(1-g)^2}{(N-1)^2(d-b^2)}.
$$
这是对亏损的必要约束，未断言实际模型中 $\mathcal W$ 有上界。若只用 $\mathcal W\lesssim_N V/X$，(1) 仍可有随体积增长的误差。

## 以原点与全盒作两个端窗

用 $0,j,\mathbf1$ 也表示两个单位点表与全一表。取
$$
 \begin{aligned}
    G_{uv}&=\langle z_u\bar z_v\rangle,\qquad
    z_v=\sum_i v_i z_i,\\
    D(v,w)&=G_{0v}G_{\mathbf1w}+G_{0w}G_{\mathbf1v}
                      -\langle z_0 S\bar z_v\bar z_w\rangle .
 \end{aligned}
$$
按[双窗式 (1)](../doubling/twin.md#结论)，这是任意实表上的半正定型，也可用[空轴的一访余量](../../../ising-to-o-n/work/non-gaussianity/schur/gram.md#何处确实半正定)。这里 $G$ 采用复坐标。平移给 $D(\mathbf1,\mathbf1)=W$。

用一次局部量
$$
              B=\langle z_j S\bar z_0^2\rangle
                         =\frac{4a c}{N+2}.                         \tag{3}
$$
说明最后一个等号。记 $H=\beta\sum_{x\sim0}z_x,\ U=\beta\sum_{x\sim0}s_0\cdot s_x$。在原点沿 $\nabla z_0$ 分部，用测试 $\bar z_0^2 S$，给出
$$
 K B= (N+1)\langle z_0\bar z_0^2 S\rangle
           -4c+\langle U z_0\bar z_0^2 S\rangle+\langle|z_0|^4\rangle .
$$
在任意转动不变权下，由先给定 $s_0$ 后的一阶条件均值，$z_0\bar z_0^2 S$ 的期望等于 $\bar z_0 S$ 的期望乘 $4/(N+2)$。这也适用于带 $U$ 的期望，可先逐边使用条件张量。再沿 $\nabla\bar z_0$ 以 $S$ 作测试，
$$
       \langle U\bar z_0 S\rangle
             =(K-N+1)c+2-2/N.
$$
代入 $\langle |z_0|^4\rangle=8/[N(N+2)]$，得到
$K B=4[(K-N)c+2]/(N+2)$，即 (3)。

对任意非负窗 $v,w$，由四阶转动不变张量的三种配对，
$$
 \begin{aligned}
   &\tfrac12\left(
       \langle z_0 z_v\bar z_j\bar z_w\rangle+
             \langle z_0 z_w\bar z_j\bar z_v\rangle\right)\\
    &\qquad=\frac4{N^2}\langle(s_0\cdot s_j)(s_v\cdot s_w)\rangle
       +\lambda\langle z_0 z_j\bar z_v\bar z_w\rangle .
 \end{aligned}                                                       \tag{4}
$$
事实上若三种配对 $0j|vw,\ 0v|jw,\ 0w|jv$ 的系数依次为 $A,B_1,B_2$，均值为 $4A+2(B_1+B_2)$，点积乘积为 $N^2 A+N(B_1+B_2)$，末项的矩为 $4(B_1+B_2)$。

由 (3)、(4)、端点交换及平移，得到
$$
 \begin{aligned}
   \begin{pmatrix}D(0,0)&D(0,j)\\ D(0,j)&D(j,j)\end{pmatrix}
       &=\frac{8c}{N(N+2)}
                  \begin{pmatrix}1&b\\ b&d\end{pmatrix},\\
   D(\mathbf1,0)&= c^2-\lambda m,\\
   D(\mathbf1,j)&= c^2-\lambda n-\frac4{N^2}
                        \operatorname{Cov}(s_0\cdot s_j,|\sum_i s_i|^2).
 \end{aligned}                                                      \tag{5}
$$
首行中 $D(0,j)$ 直接使用
$\langle |z_0|^2 S\bar z_j\rangle=2c/N+\lambda B$，即 (4) 把两个 $0$ 放在同一对，另两枚为 $\mathbf1,j$。末行的协方差正好是 $X'/3$，无向边数为 $3V$。对 $\mathbf1$ 与 $j$ 分别减去其在 $0$ 上的 $D$ 正交投影，再用 Cauchy，即得 (1)。

## 中心正号

首先
$$
        0\le a\le g,\qquad
        0\le g-a\le\frac{1-g}{N-1}.
$$
$a\ge0$ 用 (3) 的同号配对，$a\le g$ 用[带一荷的根次数 (1)](../doubling/charge.md#逐阶比较)中 $e_1\le e_0$，即 $K+N/X-N\le K g$。最后一个上界用[共端点和 (3)](../inequality/triangle.md#传递图的磁化率)给的 $(N-1)(1-1/X)\le K(1-g)$。其中根次数比较的证明在 $N=2$ 仍适用，只用两荷源的稳定近似。在 $N=2$ 也可不使用 $a\le g$，因为 $\lambda=0,b=g$ 已足够 (2)。

再由[均匀两枚标签 (4)](../doubling/charge.md#均匀两枚端点标签)
$$
     m\le \frac{2N}{N+2} c^2,\qquad
     m\le n\le \left[1+\frac{2(1-1/X)}K\right]m .
$$
故 $r$ 在所述区间，$\ell\le1-b$，且
$$
 \begin{aligned}
   (N+2)\ell
        &\ge 4(1-b)-2(N-2)(1-1/X)/K\\
        &\ge \left(4-3\frac{N-2}{N-1}\right)(1-g).
 \end{aligned}
$$
这正是 (2) 的下界。未用磁化率或真实能量的温度单调性。
