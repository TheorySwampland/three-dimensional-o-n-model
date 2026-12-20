# 四点纯幂图中相邻两边的全角比较

固定整数 $N\ge3$。四个单位球面自旋先验独立均匀，记
$$
                X_{ij}=\frac{1+s_i\cdot s_j}2,\qquad
                \alpha=(N-1)/2 .
$$
在 $14,23,24,34$ 各放非负整数次幂的边权
$$
                      X_{14}^{a} X_{23}^{b} X_{24}^{c} X_{34}^{d}.
$$
给定 $x=X_{12},y=X_{13}$ 时，该乘积的先验条件均值 $F(x,y)$ 对数超模，即所有保序二阶子式非负。这是整个 $[0,1]^2$ 的核比较。连同[对边的同阶展开](four.md#固定纯幂的双角核)，四点图中任意两条边的条件角核都有这一性质，前提是其余四条边为上述纯幂。两条被测边上的单变量非负乘子不影响二阶子式的符号。

## 一条边的展开

固定 $s_1$，写 $t_i=X_{1i}$，余方向为 $\eta_i\in S^{N-2}$。先验下 $t_i$ 各自服从 $\mathrm{Beta}(\alpha,\alpha)$，独立于余方向。置
$$
      A=t_i t_j,\qquad B=(1-t_i)(1-t_j),\qquad z=\eta_i\cdot\eta_j,
        \qquad X_{ij}=A+B+2\sqrt{AB}\,z .
$$
对余方向的 $l$ 次归一带状球谐，$X_{ij}^m$ 的系数按积分而非按维数倍计，为
$$
 \begin{aligned}
 c_l^{(m)}(A,B)
   &=\int P_l^{(2\alpha)}(z)(A+B+2\sqrt{AB}\,z)^m\,d\omega_{2\alpha}(z)\\
   &=m!(\alpha)_m\sum_{k=0}^{m-l}
        \frac{A^{k+l/2} B^{m-k-l/2}}
         {k!(m-l-k)!(\alpha)_{k+l}(\alpha)_{m-k}}.                    \tag{1}
 \end{aligned}
$$
空和为零。由[维数移动](terminal.md#球谐的维数移动)，提取 $l$ 次只需对被积函数求 $l$ 次导数、除以 $2^l(\alpha)_l$，改在 $2(\alpha+l)$ 维求平均。再用[两个独立方向的指数平均](four.md#在一对反向时计算)，即
$$
 \int B_\beta(w(A+B+2\sqrt{AB}\,z))\,d\omega_{2\beta}(z)
            =B_\beta(wA)B_\beta(wB),\quad
 B_\beta(v)=\sum_{k\ge0}\frac{v^k}{k!(\beta)_k},
$$
取 $\beta=\alpha+l$ 后比较 $w^{m-l}$ 的系数，得到 (1)。

积分余方向 $\eta_2,\eta_3,\eta_4$ 时，三角形三条边只能取相同的 $l$，每项为三个 $c_l$ 之积乘球谐维数 $D_l$，由正交基的再生公式即得。若 $b,c,d$ 中有零，只有 $l=0$。由 (1) 各边的零次核都是 $\sum_k w_k f_k(t_i)f_k(t_j)$，其中 $w_k>0$、$f_k(t)=t^k(1-t)^{m-k}$。$f_{k+1}/f_k$ 递增，故该核二阶全正。三边相乘再对 $t_4$ 以单点权 $t_4^a$ 积分，保持二阶全正，可用二阶 Cauchy–Binet。以下设 $b,c,d>0$。

## 四个整数的权

记三条边在 (1) 中的求和指标为 $k_{23},k_{24},k_{34}$。令
$$
 u=k_{23},\quad v=k_{23}+l,\qquad
 i=v+k_{24},\quad j=v+k_{34},\qquad h=i+j-u-v .
$$
于是 $i,j,h$ 正好是 $t_2,t_3,t_4$ 的幂，$t_4$ 暂不算直边 $14$。支持为
$$
      0\le u\le v\le b,\qquad v\le i\le c+u,\qquad v\le j\le d+u .     \tag{2}
$$
每个合格四元组唯一确定原指标。积分 $t_4$ 后，除去全局正常数，
$$
 F(x,y)=\mathrm{const}\sum_{(2)}
       M(i,j,u,v)\,x^i(1-x)^{b+c-i}\,y^j(1-y)^{b+d-j},
$$
其中
$$
 \begin{aligned}
 M(i,j,u,v)&=
     \frac{D_{v-u}}{u!(b-v)!(\alpha)_v(\alpha)_{b-u}}\,
     A_c(i-u) B_c(i-v) A_d(j-u)B_d(j-v) W(h),\\
 A_m(t)&=\frac1{(m-t)!(\alpha)_t},\qquad
 B_m(t)=\frac1{t!(\alpha)_{m-t}},\\
 W(h)&=\mathrm B(\alpha+a+h,\ \alpha+c+d-h).
 \end{aligned}                                                        \tag{3}
$$
以下证 $M$ 在四个通常次序下满足 FKG 格条件。

## 逐个比较混合差分

先在支持内的单位方格计算。对 $2\alpha=2$，球谐维数依次为 $1,2,2,\ldots$。对 $2\alpha\ge3$，
$$
          D_l=\frac{(2l+2\alpha-2)(l+2\alpha-3)!}
                        {l!(2\alpha-2)!}.
$$
两种情形 $D_l$ 均对数凹，故 $D_{v-u}$ 关于 $u,v$ 对数超模。$W(h)$ 对数凸，所以对 $(i,j)$ 与 $(u,v)$ 的混合对数差分都非负。余下四对中它的贡献相反，正好由相关的阶乘补偿。

例如对 $(i,u)$，令 $t=i-u$，方格的左下角取为当前四元组。需验证
$$
 \frac{A_c(t)^2}{A_c(t-1)A_c(t+1)}
   =\frac{c-t+1}{c-t}\frac{\alpha+t}{\alpha+t-1}
   \ \ge\
      \frac{W(h-1)W(h+1)}{W(h)^2}
   =\frac{\alpha+a+h}{\alpha+a+h-1}
                   \frac{\alpha+c+d-h}{\alpha+c+d-h-1} .             \tag{4}
$$
由 (2)，$h=t+(j-v)\ge t$ 且 $c+d-h\ge c-t$，再用 $a\ge0,\alpha\ge1$ 即得。该方格的四角在支持内，故所有分母正。对 $(i,v)$，取 $t=i-v$，左边相应换为
$$
           \frac{B_c(t)^2}{B_c(t-1)B_c(t+1)}
             =\frac{t+1}{t}\frac{\alpha+c-t}{\alpha+c-t-1}.
$$
此时 $h=t+(j-u)$，仍有 $t\le h\le t+d$，故同样控制 (4) 的右边。另两对交换 $(i,c)$ 和 $(j,d)$ 即可。

说明从单位方格到整个支持。将 (2) 外的权置零。(2) 由一组坐标差上界与单坐标界组成，逐坐标最大、最小均封闭。任意两个可比的合格点之间，可沿单位正步从小者到大者。确实若待增加的坐标被一条取等的差约束挡住，右端的另一坐标也必须增加，沿该要求继续。除单坐标界外，每个有向约束圈的上界之和严格正，因为这样的圈必经过上界 $c$ 或 $d$，所以不能一直取等。单坐标上界也不会挡住尚应增加的坐标。

对任意两个合格点，令它们的最小、最大分别为 $m,M_*$。从 $m$ 分别走到这两个点，得到两条各用互异坐标组的路径。将两条路径上的步数按照任意前缀各取一段再合并，结果恰是两个前缀终点的逐坐标最大值，仍合格。在两条路径生成的矩形上累加上述单位方格不等式，即得两点权之积不超过 $m,M_*$ 的权之积。这完成 (3) 的格条件。

## 读出角核

对固定 $0<x,y<1$，乘入 $x,y$ 的两个幂权并归一化，不破坏格条件。因而 $\operatorname{Cov}(i,j)\ge0$，有
$$
               \partial_x\partial_y\log F(x,y)
                    =\frac{\operatorname{Cov}(i,j)}
                             {x(1-x)y(1-y)}\ge0 .
$$
在矩形上积分并用连续性包括端点，得到所述全角比较。
