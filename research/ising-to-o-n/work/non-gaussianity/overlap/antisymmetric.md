# 靠拢一枚真实磁端时的反对称读数

**研究推导，待复核。** 采用[五枚格点](terminaltriple.md#五枚格点)的零场三维最近邻单位球面、偶周期磁化率端点、原温度周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录和直连稀疏放大。此处给一份稀疏所必需的两次取限不交换。结论用固定有限 $N\ge4$，格点恒等式只须三分量。

## 同一份末图

在 $w,w'$ 的直连桥上以 $i$ 处的实际时间取样，用概率 $\nu_i$，整桥末图为 $q$。取三个相互正交的实色 $X,Y,Z$，各含 $\sqrt2$ 及所在图的实际半径。另取四个内格点 $j,k,a,c$，置
$$
     D_i(a,j;k,c)=\frac1{gb^2}\int d\nu_i\,
       \big\langle (X_a Y_j-X_j Y_a)\,Z_j X_c Y_k Z_k\big\rangle_q .
$$
$g,b$ 是内尺度普通二点和二荷单位。此式是线性读数，不要求 $q$ 为平移不变图。以
$$
       R_i(a,c)=\int d\nu_i\int K_{q'}(j,k)/b^2\,d\mu^q_{ac}/g,
       \qquad
       O_i(a,c)=\int d\nu_i\int\tau_{k\to j}\,d\mu^q_{ac}/g
$$
表示[有向二访与余圈 (2)](terminaltriple.md#五枚格点)，注意次序从 $a$ 经 $k$ 再到 $j$ 才去 $c$。有限图上有
$$
      D_i(a,j;k,c)=R_i(a,c)/2-O_i(a,c),\qquad
                      D_i(j,j;k,c)=0 .                             \tag{1}
$$
确实在第一项三实色各自唯一配对，端对为 $ac,jk,jk$。$K_{q'}(j,k)$ 含两份相同的指定配对，所以这里只取一半。第二项的端对为 $jc,ak,jk$，正是一条指定路的两次切口，见[有序三访的切法](cubic.md#三次切开)。即使 $a=j$ 仍可按原有腿号指定端对，这时两份端对表相同。

当 $N\ge5$，还可取另外两根正交实轴的复荷 $z=s^4+\mathrm i s^5$。这时不用显式保留 $\nu_i$，有
$
    D_i(a,j;k,c)
      =\frac{\big\langle z_w z_{w'}\bar z_i^2
                 (X_aY_j-X_jY_a)Z_j X_c Y_k Z_k\big\rangle}
                   {m A_i b^3 g} ,
$
右侧全在未改动的原图。确实复平面中的两根弱腿只能分别接到 $i$ 的两根负腿，接回即是 $mb A_i\,d\nu_i$。因此对四座盒上这个带远端的反对称物理量，上述取限障碍也可不用随机末图表示。四分量下仍保留 (1)。

## 在正距离读数后再靠拢

沿任意一份[三位置的系数](fiber.md#全部磁阶) $C_i=C_{i,r}$ 的位置弱星聚点 $C_i^*$。以下 $i,j,k,c$ 在四座互离的固定内紧盒上，取任意连续权 $u(x_i,x_j,x_k,x_c)$。取支在 $1<|x|<2$ 内的光滑非负概率密度 $\varphi$，记 $\varphi_s(y)=s^{-3}\varphi(y/s)$。则
$$
  \boxed{\quad
      \lim_{s\downarrow0}\lim_r\int u\,\varphi_s(x_a-x_j)
                  D_i(a,j;k,c)\,d\ell^{\otimes5}
          =\alpha^2\int u\,(2 C_i^*-1)G_{jk}^2 G_{jc}\,d^4x .
        \quad}                                                     \tag{2}
$$
右侧 $d^4x$ 表四份三维位置的体积测度。固定小 $s>0$ 时五个位置都有正间隙，作有限个分离小盒的覆盖即可用[终端读数](terminaltriple.md#五枚格点)。对 $R_i/2$ 得 $2\alpha^2 C_i^* G_{jk}^2 G_{ac}$，对 $O_i$ 得 $\alpha^2 G_{ka}G_{kj}G_{jc}$，因 $\chi_i$ 弱星趋一。送 $s\downarrow0$ 只用分离磁核连续性。

可选前三座盒使在全部位置上
$$
     \epsilon=G_{ij}/G_{jk}\le1/16,\qquad
                           G_{ij}/G_{ik}\le2 .
$$
只须将 $k$ 盒靠近 $j$ 盒，再把两盒的半径缩到间距的一小部分，因为 $G$ 在零点发散。按[合角约束 (2)](envelope.md#归一化)，先在弱角与 $i$ 合并时得 $C_k^*\le(1+G_{ik}/G_{ij})^2$，再与 $j$ 合并得
$$
      C_i^*\ge(1-\epsilon)^2-C_k^*\epsilon^2 .
$$
将三座盒取得使 $G_{ik}/G_{ij}$ 也至多二，于是 $C_i^*\ge1-2\epsilon-8\epsilon^2\ge27/32$。故对任意非负 $u$，(2) 右边至少为
$$
                         \tfrac12\alpha^2\int u G_{jk}^2G_{jc}\,d^4x .
$$
这份下界对每份弱星聚点都成立。特别若能从原图证明在这一配置下 (2) 左边随壳缩小消失，即可排除直连稀疏。只在相邻格点控制反对称磁差，仍不能把上式中先取的正距离格距极限换成 (1) 的重合读数。

## 无外腿时所有分量的单处判据

另给一份不加外腿的结论。只取本页的端点态、W、宽纪录及[混色磁链](../duplicate/mixed.md#混色的分离极限)的共同子列。现在固定有限 $N\ge3$，不预设稀疏或饱和。给定格点坐标面反射 $\theta$，真位置 $x$ 严格在正侧，$y$ 也在正侧且 $y\ne x$。以 $j,a$ 为其格点近似，用未改变的原图定义
$$
         J_R(y,x)=(X_aY_j-X_jY_a)Z_j/(\sqrt g\,b) .
$$
$X,Y,Z$ 为三个正交的实分量各乘 $\sqrt2$。写 $G_{uv}=G(u-v)$，$K_{uv}=K(u-v)$。则
$$
 \begin{aligned}
     \lim_R\langle J_R(y,x)\,\theta J_R(y,x)\rangle
          &=K_{x,\theta x}G_{y,\theta y}
            -2\alpha^2 G_{y,\theta x}G_{x,\theta x}G_{x,\theta y},\\
     \lim_{y\to x}\lim_R\langle J_R(y,x)\,\theta J_R(y,x)\rangle
          &=G_{x,\theta x}
                        (K_{x,\theta x}-2\alpha^2G_{x,\theta x}^2).
 \end{aligned}                                                       \tag{3}
$$
确实平方中的两个不换端项各为 $K_{x,\theta x}G_{y,\theta y}/2$，因两个普通磁端只能互接。两个换端项中，含磁腿的连通式按磁链给 Wick 值，各为 $\alpha^2 G_{y,\theta x}G_{x,\theta x}G_{x,\theta y}$。同侧 $y,x$ 间的磁腿颜色不同，没有任何同侧的奇异缩并。分离核连续给第二行。

特别，若只对**一张坐标面和一处正侧真位置**能证明 (3) 的二重极限为零，就有
$$
                         K=2\alpha^2G^2
$$
在全部非零位移上成立。事实上 $B=K-2\alpha^2G^2$ 满足 $B(x-\theta y)$ 对正侧位置半正定，见[真面余方差 (1)](../frame/predict.md#结论)。取面为第一坐标零面，置 $d=x_1>0$。因 $G(2d e_1)>0$，有 $B(2d e_1)=0$，由 Cauchy 得 $B(x-\theta y)=0$ 对任意正侧 $y$ 成立，故 $B$ 在第一坐标大于 $d$ 的所有位移上消失。用 $3d/4$ 代替 $d$ 再重复，最后用偶性与连续性即可。其逆命题由 (3) 直接成立。若有整核饱和则 (3) 的第二行恰为 $2\alpha^2 G_{x,\theta x}^3>0$。这里把缺口缩到一个无迹三腿读数的反射范数，仍需在格距一致的意义下控制它。

## 另一侧可以完全固定

实际上 (3) 的判据只须一份线性检验。仍取 $x$ 在正侧，固定 $k$ 的极限位置 $z=\theta x$，再固定一个负侧点 $v\ne z$，令 $c$ 为其格点近似。则
$$
  \boxed{\quad
   \lim_{y\to x}\lim_R
      \left\langle J_R(y,x)\frac{X_c Y_k Z_k}{\sqrt g\,b}\right\rangle
       =\tfrac12 G(x-v)\,B(x-z) .
       \quad}                                                       \tag{4}
$$
事实上分离公式恰为
$G(y-v)K(x-z)/2-\alpha^2 G(y-z)G(x-z)G(x-v)$，是 (3) 展开中的一个不换端项减一个换端项。因 $G(x-v)>0$，单独对任意选定的一份 $x,v$ 证明 (4) 左边沿一列靠拢点趋零即已足够。

也可将 $y$ 换成一整座平滑壳。具体地，固定小 $s$ 后在 $J_R$ 中按 $d\ell(a)\varphi_s(x_a-x_j)$ 平均，先送格距再令 $s\downarrow0$，(4) 右边不变，因为在每一份固定壳上分离公式一致。这个版本只要一根有界密度磁窗向一枚真二荷移动，对侧普通点和真二荷始终保持固定正距。
