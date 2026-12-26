# 正场刚度的平方根下界与发散点的化学势

**研究推导，待复核。** 三维最近邻单位球面，$\beta\in\mathcal D_N$。写 $T$ 为齐次场 $hX$ 中一根横轴的二点，$H$ 为纵轴协方差，$D=T-H$。取
$$
 \chi=M(h)/h=\sum_y T(y),\quad
 \xi^2=\frac{1}{6\chi}\sum_y |y|_2^2T(y),\quad
 \rho(h)=h^2\chi\xi^2,\quad d=(\chi\xi^2)^{1/3}.
$$
这里 $\rho(h)$ 是带场的角响应。对任意 $N\ge3$，$0<h\le1$，有
$$
 \boxed{\qquad
         1\ \le\ h\sum_y\sqrt{D(y)}
               \ \le C h d^2,\qquad
         \rho(h)\ge c\sqrt h .
    \qquad}                                                        \tag{1}
$$
因此仍用 $N\ge3$，任意充分大 $R$，若 $g$ 为沿一格轴加单平面化学势的体增压，取实场 $h$ 如下，
$$
          h M(h)=g(1/R)=b,
$$
则
$$
 \boxed{\qquad
          b\gtrsim R^{-8/3}\chi(h)^{-1/3}
                   \gtrsim R^{-10/3}.
          \qquad}                                                  \tag{2}
$$
不要求 $m_*=0$，常数可在正紧逆温区间统一。对每个固定 $N\ge2$ 和 $\beta\in\mathcal D_N$，在足够小的自变量上有
$$
   \boxed{\qquad
          g(\mu)\gtrsim|\mu|^{10/3},\qquad
          e(v)=g^*(v)\lesssim |v|^{10/7} .
          \qquad}                                                  \tag{3}
$$
$N=2$ 用[一荷柱的更强结论](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)。下面 (1) 的切面步骤需要两根横轴。这个推导不依赖[异号源与正场的往返](return.md)，也未将 (1) 延到二维内自旋。

## 同号平方根和不能小

对每个大偶周期盒在场 $h$ 下记 $A_1=\sum_j\sqrt{D(0,j)}$，暂保留体积依赖。正场核的指数尾保证该和随体积收敛，因 $0\le D\le2T$。把两张荷源写作 $u=r h\mathbf1/2$、$v=h\mathbf1/2$，记 $D(r)=-F_{uu}(u,v)$，$A_r=\sum_j\sqrt{D_{0j}(r)}$，见[单表比较](thinning.md#单表比较)的记号。$r=1$ 时还原 $D$。只在 $0\le r\le1$ 上用[同号源的 Riccati 比较](../disorder/thermal.md#有限周期配分的一段无零区)，
$$
      A_r\le A_1+\frac h2\int_r^1 A_s^2\,ds .
$$
该比较由同号第三导数的三角形界得到。若无限体积的 $h\sum\sqrt D<1$，则在所有充分大偶盒 $A_1\le1/h$，故 $A_r\le2/h$。另一方面有限盒的零场单轴磁化率满足
$$
 \begin{aligned}
      \chi_{\!L}(0)/N
        &=h^{-2}\,\frac{2}{|\Lambda|}
                          \left.\partial_r F(r v,v)\right|_{r=0}\\
        &=M_L(h)/h
                         +\tfrac12\int_0^1 \sum_j D_{0j}(r)\,dr .
 \end{aligned}                                                     \tag{4}
$$
这里 $\chi_{\!L}(0)$ 按点积计，括号零表示外场。确实 $F(rv,v)$ 等于实场 $h\sqrt r$ 的对数配分增量，二次微分为 $-(h^2/4)|\Lambda|\sum_j D_{0j}(r)$。右端有界将违反发散集定义。由此得第一项下界。这个检验不需要进入负源，亦未用温度单调性。

## 截面的宽度取实际二阶矩的立方根

不论该温度是否在发散集，带场横向核都满足
$$
           \sum_y (1+|y|_\infty)^2 e^{c|y|_\infty/d} T(y)
                            \lesssim \chi\xi^2=d^3 .
                                                                    \tag{5}
$$
这是[横向切面 (3)–(6)](../disorder/overlap.md#正场尺度)按实际矩选宽度的结果。取 $l=\lceil C_0 d\rceil$，其中 $C_0$ 充分大。在 $l/2$ 至 $l-1$ 选一层，出边收缩系数至多为 $C\chi\xi^2/l^3\le1/2$。这是因为该段横向核的和至多为 $C\chi\xi^2/l^2$，每点出边至多六条。于是对于 $j\ge1$，
$$
         \sum_{|y|_\infty>jl}T(y)
                  \le C 2^{-j}\chi\xi^2/l^2 ,
$$
第一段直接用二次矩，往后在原点用所选切面，上界中另一端的剩余距离至少为 $(j-1)l$。由此得 (5)，其中常数项用 $\xi$ 一致离零，取整用 $d$ 一致离零。两者都由 $T(e_1)$ 的正下界与 $T(0)\le1$ 得到。

在 (5) 用 Cauchy，
$$
       \left(\sum_y\sqrt{D(y)}\right)^2
          \lesssim d^3 \sum_y
                   \frac{e^{-c|y|_\infty/d}}{(1+|y|_\infty)^2}
          \lesssim d^4 .
$$
这给 (1)。又若 $h d^2$ 有界，则在 $\epsilon d\le|y|_\infty\le C_\epsilon d$ 上必有 $\sum D(y)\gtrsim d$。确实小球在平方根和中最多占 $C\sqrt\epsilon\,d^2$，大球外由同一带权估计指数小。余段由 (1) 再用一次 Cauchy 得到此断言。因而达到 (1) 的幂阶需要远端实际质量。

## 取与化学势相配的实场

由[发散集上的正增压](../neutrality/plateau.md#增压与定荷能)，$b>0$，又 $g(1/R)\lesssim R^{-2}$。故可取唯一 $h\in(0,1]$ 使 $hM(h)=b$。用[联合凸性 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)在 $\mu=1/(2R)$ 处，
$$
              b\,\xi^2/(8R^2)\lesssim b .
$$
因而 $\xi\lesssim R$，由[最大相关与二阶矩比较](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)，$\chi\lesssim \xi^2\lesssim R^2$。而 (1) 等价于 $hM(h)\gtrsim \chi^{-1/3}\xi^{-8/3}$，得 (2)。共轭化给 (3)。如果 $a=R^3g(1/R)\le1$，还可在 (2) 将 $\chi(h)$ 换成 $C(R)$，因为 $r(h)=Ra^{-1/3}\in[R,R/a]$，在[平台区间](../neutrality/plateau.md#增压与定荷能)内。能用该页 (5) 时可以进一步换成 $X_R$。

正场刚度在 (1) 仍允许趋零。没有由此得到 $m_*(\beta)>0$。
