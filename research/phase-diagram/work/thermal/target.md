# 树的指定终点、两点时间和三分量的两处投影

采用[余圈和树](forest.md)的正场有限图。固定 $N=3$，$X_i=(1+T_i)/2$，另两根正交轴为 $Y,Z$，记 $K_{ij}=\mu(Y_iY_j)$、$M_i=\mu T_i$。$t_i$ 是开迹占据的时间份额，$r(i)$ 是从 $i$ 沿树到场点以前最后经过的普通点，$i$ 不活动时约定没有这样的点。以下为研究推导，待复核。

## 精确的指定终点公式

任意 $i,j$ 及有界 Borel 函数 $F$，有
$$
     \boxed{\qquad
       \mathbb E[t_i\mathbf1_{r(i)=j}F(t_i,t_j)]
                         = h_j\mu[Y_iY_j F(X_i,X_j)] .
        \qquad}                                                      \tag{1}
$$
这也允许 $i=j$。$Y_iY_j$ 虽可为负，但在只读 $T_i,T_j$ 的函数上给正测度，例如给定除 $Y$ 的符号外的所有坐标后用符号 Ising 即得。

证明将 (1) 的 $F=1$ 版本用于改变后的场，见[终点恒等式 (1)](forest.md#结论)。在 $i,j$ 的并集上每点把 $h_k$ 改为 $h_k+u_k$，幅度足够小。按[树展开前的密度 (4)](laguerre.md#给定记录之后的测度)，改场在未归一的图权中多出
$$
          \prod_k e^{u_k(2t_k-1)}
                      (1+u_k/h_k)^{\mathbf1_{\{r(k)=k\}}}.
$$
在 $r(i)=j$ 时，所改的场只有 $j$ 处产生根的因子，恰与右侧的 $h_j+u_j$ 相消。归一化因子共同消去，得两个点时间的 Laplace 变换恒等式。紧支概率的矩决定性给出 (1)。

若 $p_i(x)$ 是 $X_i$ 的概率密度，则
$$
 \boxed{\begin{aligned}
      \Pr(r(i)=i,\ t_i\in dx)&=2h_i(1-x)p_i(x)\,dx,\\
      \Pr(t_i\in dx)&=p_i(0)\,\delta_0(dx)+(1-x)p_i'(x)\,dx .
 \end{aligned}}                                                       \tag{2}
$$
第一式在 (1) 中除以 $t_i$，用 $\mu(Y_i^2\mid X_i)=2X_i(1-X_i)$。第二式先对光滑 $F(t_i)$ 将 (1) 对 $j$ 求和。整体转动给
$$
   \mathbb E[t_i F(t_i)]
          =\mu[T_i F(X_i)-Y_i^2 F'(X_i)/2]
          =\int_0^1 F(x)x(1-x)p_i'(x)\,dx .
$$
有限图中 $p_i$ 光滑到端点，由球面的整函数密度作方位角平均即可。剩余的质量由归一化确定。与[单点命中数](hit.md#给定点外的全部双射)的密度也相符。

## 两处时间的条件极限

令 $i\ne j$ 且 $K_{ij}>0$，$D_{ij}=M_i+M_j+K_{ij}$。有
$$
 \boxed{\begin{aligned}
    \frac{\Pr(r(i)=j)}{3h_j K_{ij}} &=1-O(M_i),\\
    \left\|\mathcal L((t_i,t_j)\mid r(i)=j)
               -\operatorname{Beta}(1,2)\otimes
                 \operatorname{Beta}(2,2)\right\|_{\rm TV}
                     &\le C D_{ij}.
 \end{aligned}}                                                      \tag{3}
$$
第一行表示左侧不超过一、差至多为 $C M_i$。单独的 $t_i$ 条件律与 $\operatorname{Beta}(1,2)$ 的距离已至多 $C M_i$，不需 $D_{ij}$ 小。常数绝对。故在磁化趋零且两端分离到 $K_{ij}\to0$ 时，树的有向根事件选择出两种不同的点时间。

以下也证明一个仅含自旋的表述。记 $\mathbb P_{ij}$ 为在 $X_i,X_j$ 上用 $Y_iY_j/K_{ij}$ 读出的概率，$\nu=\operatorname{Beta}(2,2)$。有测度下界
$$
                   \mathbb P_{ij}\ \ge\ (1-C D_{ij})\,\nu\otimes\nu.
                                                                     \tag{4}
$$
两个边缘都是 $\operatorname{Beta}(n+2,2)$，$n=0,1,\ldots$，的正混合，第一边缘中 $n>0$ 的总权至多 $10 M_i$，第二边缘用 $j$ 代替 $i$。

## 三个小矩

首先
$$
       0\le\mathbb E_{ij} T_i\le 2M_i,\qquad
       0\le\mathbb E_{ij} T_j\le 2M_j,\qquad
               \mathbb E_{ij} T_i T_j\le M_i M_j+K_{ij}.             \tag{5}
$$
前两项用[两同点腿的上界 (2)](contact.md#结论)。最后一项先写
$$
     \mu[(T_i T_j-Z_iZ_j)Y_iY_j]\le M_iM_j K_{ij} .
$$
这是[两平面比较 (3)](../disorder/stiff.md#正场下的两类路径)的有限图证明，不需要平移不变。给定 $T,Z$ 的平面半径，第一因子的圆周均值非负且随半径增加，第二个符号系统的 $Y_iY_j$ 均值非负且随此半径减少。再用同号开链上界即可。另取 $z=Y+\mathrm i Z$，绕 $T$ 轴平均给
$$
         \mu[Z_iY_i Z_jY_j]=\mu[z_i^2\bar z_j^2]/8
                       \le (\mu[z_i\bar z_j])^2/4
                       = K_{ij}^2,
$$
其中不等式是[单侧荷源对数凹 (2)](../../../ising-to-o-n/work/phase-diagram/charge.md)用于垂直于场的两轴。这证明了 (5)。

## 只留下两点及场点

对原场图只在 $i,j,g$ 之外作[自旋量双射](spinor.md#两种颜色和一枚箭的记号)，保留三处单位自旋量 $v_i,v_j,v_g$，其中 $v_g=(1,0)$。其余处的路径均收缩到这三点间的有向边，各点入出平衡。有向自环权一，双向对消的边对分别给
$$
          x=X_i,\qquad y=X_j,\qquad P=|\langle v_i,v_j\rangle|^2
                                 =(1+s_i\cdot s_j)/2 .
$$
对消后若还有边，必是同向三角形的重复。用
$$
      R=\langle v_g,v_i\rangle\langle v_i,v_j\rangle
                               \langle v_j,v_g\rangle,\qquad
                    \operatorname{Re}R=P/2+(T_i+T_j)/4 .
$$
故固定 $i,j$ 的未归一密度是下列形式的非负系数和，
$$
                  x^a y^b P^c\,\operatorname{Re}(R^d),
                      \qquad a,b,c,d\in\mathbb N_0 .                 \tag{6}
$$
取实部用全部箭反向的对称。每个矩阵元模至多一，正系数总和可固定三点同向计算，有限图上一切逐项运算成立。

给每项乘 $Y_iY_j$ 并积分两点方位角。所得关于 $x,y$ 的密度逐项非负。确实取方位角差 $\theta$，同时转动消去的公共角给 $Y_iY_j$ 一个正的半径因子乘 $\cos\theta$，另有
$$
     P=xy+(1-x)(1-y)+2\sqrt{xy(1-x)(1-y)}\cos\theta,
        \qquad
     R=xy+\sqrt{xy(1-x)(1-y)}e^{\mathrm i\theta}
$$
（可改变 $\theta$ 的符号）。所以所取 Fourier 系数非负。略去零项，就可对这些密度的归一版作概率混合。

给出这一步每一项的 $x$ 边缘。保留 $i,g$，先在 $j$ 处作球面积分，其中 $Y_j$ 是额外的一对指标，带矩阵 $\sigma_Y$。各配对中若它落在闭圈或 $g$ 到 $g$ 上，因迹或 $++$ 元为零而消失。若在 $i$ 到 $i$ 上，给 $Y_i$，其它端点收缩只给 $x$ 的非负整次幂。若在 $i,g$ 之间，方向相反的两项合并后仍给 $Y_i$ 乘该种幂的非负倍数，因为 $2\operatorname{Re}(\bar v_{i,+}v_{i,-})=Y_i$。原来的 $x^a$ 不受影响，$d$ 个三角形的 $d$ 支直达 $i,g$ 间的同向箭，至多一支能与带矩阵的反向路径一起用掉。因此再乘外面的 $Y_i$ 并作方位平均，边缘是
$$
             x^{n+1}(1-x),\qquad n\ge a+(d-1)_+
$$
的非负组合。$y$ 边缘同理。归一后每个这样的分量有 $\mathbb E T_i=n/(n+4)$。所以 (5) 证明了 (4) 后的边缘断言，也将所有 $a+b>0$ 或 $d\ge2$ 项的总权压到 $10(M_i+M_j)$ 以下。

## 其余三角形

余下只有 $P^c$ 和 $P^c\operatorname{Re} R$。在 $Y_iY_j$ 及 $T_iT_jY_iY_j$ 的积分中，后者可用 $P^{c+1}/2$ 代替，含 $T_i+T_j$ 的项由同时对径消失。对单项 $P^l$，$l\ge1$，有
$$
       \frac{\int T_iT_j Y_iY_j P^l}
            {\int Y_iY_j P^l}
                       =\frac{l-1}{5(l+3)}.
$$
确实 $P^l$ 归一后在 $j$ 的一次、二次球谐乘子分别为 $l/(l+2)$、$l(l-1)/[(l+2)(l+3)]$，沿 $s_i$ 积分 $(1+v)^l/2^l$ 乘 $v$ 及 $(3v^2-1)/2$ 可直接核算。余下用 $\int T_i^2Y_i^2/\int Y_i^2=1/5$。所以 $l\ge2$ 的分量至少给 $1/25$。先前舍去的分量对这个比值最多给负一，故 (5) 将这里 $l\ge2$ 的总权也压到 $C D_{ij}$ 以下。$l=1$ 对应的 $P$ 与 $\operatorname{Re} R$ 两项按方位角积分后都恰好给 $\nu\otimes\nu$。得到 (4)。

最后在 (1) 除以 $t_i$，即在 $\mathbb P_{ij}$ 上乘 $1/x$。每个 $\operatorname{Beta}(n+2,2)$ 的该负矩为 $(n+3)/(n+1)\le3$，$n=0$ 时恰取三。故终点概率、第一处边缘及舍去部分的权重都如 (3)，而保留分量乘权归一后即为所列两种 Beta 的乘积。
