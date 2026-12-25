# 同一混合近根的所有中间尺度满足一张半正定表

**研究推导，待复核。** 取[三档公式](nested.md#结论)的全部假设和记号。任意固定的有限尺度表，末档 $s$，记前面的档构成 $I$，含首档 $r$。取共同子列，使 $H_{ij}$ 都有极限，以下用相同符号表示极限。置
$$
                H=(H_{ij})_{i,j\in I},\qquad
                  h=(H_{is})_{i\in I}.
$$

## 结论

若 $c_s\to0$，则
$$
     \boxed{\quad
           \mathcal B=h\mathbf1^{\mathsf T}
                   +\mathbf1 h^{\mathsf T}-H\succeq0 .
         \quad}                                                     \tag{1}
$$
若对每个 $i\in I$ 都有 $x_s/x_i\to0$，则
$$
     \boxed{\quad
       \mathcal B-\tfrac43 H_{ss}\mathbf1\mathbf1^{\mathsf T}
                                  \succeq0 .
      \quad}                                                        \tag{2}
$$
特别对固定 $s$，有
$$
     H_{ii}\le 2H_{is},\qquad
     \Delta_{ij}=2H_{ij}-H_{ii}-H_{jj}\ge0,\qquad
     |(H_{is}-H_{js})-(H_{ik}-H_{jk})|^2
                                  \le\mathcal B_{kk}\Delta_{ij}.
                                                                    \tag{3}
$$
最后一式取 $k\in I$。覆盖 $N\ge3$，不需要三荷轴值下界。

## 在末档放大反端

置
$$
         L(f,g)=\langle z_0^2\bar z_f\bar z_g\rangle/(2c_r).
$$
按[偏离检验 (3)](deviation.md#中间尺度与母式)，$Q(F^3)/L(F^2)$ 将有限多个上半平面变量映入闭上半平面。对 (1) 取 $W=\delta_{s e_1}/V(0,s e_1),\ m=x_s c_s$，对 (2) 取 $W=h_s,\ m=x_s$。两种情形都有
$$
     L(W,W)\sim m,\qquad L(h_i,W)\sim x_i,\qquad
                        L(h_i,h_j)\sim x_i\quad (i\le j,\ i,j\in I).
$$
前者按真二荷或普通磁投影；其余各项按[净一荷的单腿传递](nested.md#净二荷的反射界)中 (5) 的末项，同档按普通磁投影即可。相邻条件保证 $m/x_i\to0$。

代入
$$
            F=\sum_{i\in I}v_i h_i/x_i+Z W/m .
$$
按[三档公式 (1)–(2)](nested.md#结论)，首式及第二式中不含 $W$ 的全部项乘 $m$ 后消失，因为 $i\le j\le k$ 的三次项上界是 $C m/x_k$。故逐系数有
$$
 \begin{aligned}
    mL(F^2)/2&=Z\sum_i v_i+Z^2/2+o(1),\\
    mQ(F^3)/3&=Z\,v^{\mathsf T} H v
                       +Z^2 h^{\mathsf T}v+\frac{d_s}3 Z^3+o(1),
            \qquad d_s=Q(W^3)/m^2 .
 \end{aligned}
$$

对 (2)，$d_s$ 趋于 $H_{ss}$。对 (1)，$d_s\ge0$ 必有界。否则把分子再除以 $d_s$，约去共同的 $Z$ 后，极限商
$$
                     \frac{Z^2/3}{\sum_i v_i+Z/2}
$$
在固定非零实 $Z$ 时关于任一 $v_i$ 有正留数，矛盾。其余变量可从上半平面逼近实值。

令 $d$ 是 $d_s$ 的任一极限。约去 $Z$ 后，关于 $v_r$ 在实极点取留数。任意实向量 $v$ 取 $Z=-2\sum v_i$，非正留数给
$$
       v^{\mathsf T} H v
           -2(\textstyle\sum_i v_i) h^{\mathsf T}v
                      +\frac{4d}3(\textstyle\sum_i v_i)^2\le0 .
$$
由此得 (1)–(2)。在 $\mathcal B$ 上取向量 $e_i-e_j$ 及 $e_k$ 作 Cauchy，得到 (3)。

## 靠内的极限

另取[混合三荷上界](mixedthird.md#结论)的假设，特别是 $N=3$ 和内端附加的三荷纪录。取 $x_s\to0$。在格距极限前固定任意 $1>z>0$，令 $i$ 为二荷比 $x_i$ 首次降至 $z$ 的档，故 $x_i\to z$。可对任意可数列 $z\downarrow0$ 作对角取列。此时
$$
 \boxed{\quad
       \lim_{z\downarrow0} H_{is}=d_*,\qquad
               |H_{is}-d_*|\lesssim_\epsilon z^{1/2-\epsilon}.
       \quad}                                                       \tag{4}
$$
这里的共同常数 $d_*$ 仍可依赖聚点。它对应[磁源分离式](isolation.md#结论)中 $d/3$。

确实若 $z/2\le z'<z$，令 $j$ 对应 $z'$，$y=z'/z$。这时
$$
 Q(h_i,h_j,h_j)/(x_i^2)\longrightarrow yH_{ij}.
$$
在 $F=X h_i+h_j$ 上用前页的传递和 $Q/L$ 的半平面性质。分子分母分别除以 $x_i^2,x_i$，得到
$$
           \frac{H_{ii}(X^3+3X^2)+3y H_{ij}X+y^2H_{jj}}
                    {X^2+2X+y}.
$$
在左边的实根 $X=-1-\sqrt{1-y}$，分母导数为负，因此分子非负。这给出
$$
       H_{ij}\lesssim H_{ii}+H_{jj}\lesssim_\epsilon z^{1-2\epsilon}.
$$
末项由[三次幂上界](mixedthird.md#结论)，这里 $0<\epsilon<1/2$。可用同一页选择的 $p$，首档辅助壳按其支撑放大。

在 (1) 的 Gram 表内，$e_i,e_j$ 的距离因此至多 $C_\epsilon z^{1/2-\epsilon}$。从每个 $z$ 向下逐次减半，一直到另一给定的更小比例附近，再作一次比例在 $[1/2,1]$ 的接续。对原子列缺的档可先取进一步子列读数，并不改变两个已取的端档。几何求和给出对任意 $0<z'<z$，
$$
             \sqrt{\Delta_{ij}}\lesssim_\epsilon z^{1/2-\epsilon}.
$$
对 $H_{ir},H_{jr}$，因两处与首档都有固定正的二荷比，按[真点替换](point.md#结论)及[偏离检验的近窗计算](deviation.md#两根最远腿)二者均为一。在 (3) 取 $k=r$ 得到 (4)。

最后在 (2) 取 $r,i$ 的二阶主子式，再令 $z\downarrow0$，得到
$$
       \boxed{\quad
                (H_{rs}-d_*)^2+\tfrac43 H_{ss}\le 2H_{rs}-1 .
             \quad}                                                \tag{5}
$$
这说明若 $H_{rs}\ne1$，则需要一份严格正的 $d_*$；单独证明 $H_{ss}=0$ 不能从这个不等式推出 $H_{rs}=1$。若能证明 $d_*=0$，则同时有 $H_{rs}=1,\ H_{ss}=0$。在双弱秩一条件下，前一等式恰是 $b(r,s)=1$。
