# 将两窗倒根质量移到有界密度

**研究推导，待复核。** 在[两份单腿亏损](../harmonic/bilateral.md#结论)的有限图上，同时控制所有短谱带上的聚集。思路是把[反向角的最小奇异值](../harmonic/resonance.md#给每一根交叉行的预算)改成奇异值计数，再让每一枚根按自己的局部费用向两侧分配质量。这样可以在格距极限以前给出到有界密度的平方运输费用，并在不交短带间合计。

## 结论

用[两窗根表](pairlaw.md#结论)的零场球面图和记号，任意有限 $N\ge2$，$f,w\ge0$，$L=G(f,w)>0$。写
$$
   q=\frac{\sqrt{R_f R_w}}{L^2},\qquad
      \Psi(z)=Z(z f/L,w)=e^{a z}\prod_i(1+\gamma_i z),\qquad
   \nu=\sum_i\gamma_i\delta_{\gamma_i},\qquad
   \omega=\max_i\gamma_i .
$$
不移动可能的零位质量 $a=1-\sum_i\gamma_i$。有一份核 $\Pi(u,dv)$，在 $\nu$ 的支撑上为概率，使
$$
 \boxed{\begin{gathered}
        c u\le v\le C u,\qquad
        \int\Pi(u,dv)\nu(du)\le C\,dv/v ,\\
   \int_{[t,2t]}\nu(du)\int\left|\log\frac vu\right|^2
                \Pi(u,dv)\le C q/t \qquad(0<t\le1).
 \end{gathered}}                                                    \tag{1}
$$
常数为数值常数。特别
$$
                  \int |v-u|^2\,\nu(du)\Pi(u,dv)\le C q\omega ,
$$
按二进带求和即可。若 $I$ 是 $[\log t,\log(2t)]$ 中的一族不交子区间，置 $m_J=\sum_{\log\gamma_i\in J}\gamma_i$。则
$$
        \boxed{\qquad
             \sum_{J\in I} m_J (m_J-C|J|)_+^2\le C q/t .
               \qquad}                                             \tag{2}
$$
确实若运输后的对数密度上界为 $C_0$，从 $J$ 出发的 $m_J$ 份质量中，至少一半必须离开 $J$ 的 $(m_J-2C_0 |J|)_+/(4C_0)$ 邻域才有足够空间。只有正的项需计算，彼此不交使各项的费用可直接相加。

取单个 $J$ 时，(2) 给 $m_J\lesssim |J|+(q/t)^{1/3}$，与[短带界](../harmonic/phase.md#结论)调节宽度所得一致。取单点区间族时得到[逐档计数](../harmonic/bilateral.md#结论)，且每一处重数按三次付费。例如若 $m=\sum_i\gamma_i^2$ 的固定正比例来自一个 $[t,2t]$，其中各相同倒根均有至少 $k$ 重，则
$$
                              k^2\,m t^2\lesssim q .
$$
若该档的全部根只在固定个点上，还有 $m^3\lesssim q t^2$。这些式子不要求取极限。

## 反向谱隙的计数形式

先固定图、一个 $t$，按[单腿二次差分](binwise.md#固定一个量级)取
$$
           L=1,\qquad R_w=q/t,\qquad R_f=q t .
$$
不平凡的情形 $q>0$。在[两源行列式 (4)](pairlaw.md#两个相反符号的方向)的逼近上，记 $A$ 的本征值为 $\alpha_i$，单位本征向量为 $e_i$，另一块为 $B_0$，交叉块为 $C$。则
$$
       \sum_{t/2\le\alpha_i\le3t}\|C^\top e_i\|^2\lesssim q+o(1)  \tag{3}
$$
即所引差分在 $1/t$ 给出的[加权行界](binwise.md#固定一个量级)。以下 $o(1)$ 只对逼近极限。

对 $x\in[1/2,3]$，置 $s=1/(t x)$，
$$
     D=(I+s A)^{-1},\quad E=(I+s B_0)^{-1},\qquad Y=sD^{1/2} C E^{1/2},
     \qquad H_s=\begin{pmatrix}(I-sA)D&Y\\Y^\top&-(I-s B_0)E\end{pmatrix}.
$$
对 $0<d<c_0$，有
$$
              \#\{\text{$H_s$ 的奇异值}\le d\}\lesssim d/t          \tag{4}
$$
在所有足够靠后的逼近上对 $d,x$ 一致。确实按[角根所在的实直线](../harmonic/resonance.md#给每一根交叉行的预算)，矩阵族 $H_s(z)$ 在 $z=0$ 为 $H_s$，在 $|z|\le1$ 有 $H_s'(z)\preceq-c_1 I$。每一个绝对值至多 $d$ 的特征值都使角 Laurent 多项式在 $-e^z$ 上出现一枚根，$|z|\le d/c_1$，按重数计。在 $\theta=\pi-d$ 的负对数模角导数里，每枚这样的根都贡献
$\sin\theta/(2(\cosh z+\cos\theta))\gtrsim d^{-1}$，其余根同号。逼近的角导数由[同向角曲率与实角斜率](../harmonic/resonance.md#正角曲率始终至多两倍交叉强度)及正实场值的紧集正底，上界为 $C/t$。这就证明 (4)。

对 $t/2\le\alpha_i\le3t$ 在实线上给点 $y_i=\alpha_i/t$ 分配半径
$$
                    h_i=\min\{1/4,\|C^\top e_i\|/t\}.
$$
由 (4) 可知各 $h_i>0$。对任意区间 $J$，
$$
          \#\{i:[y_i-h_i,y_i+h_i]\subset J\}\lesssim |J|/t .        \tag{5}
$$
长度有正底时只用 $\operatorname{tr} A\le2$。否则任选一个所数的中心为 $x$，则各个所数的 $(e_i,0)$ 在 $H_s$ 作用下长度至多 $C_2 |J|$，因为上块的长度为 $|x-y_i|/(x+y_i)$，下块至多 $s\|C^\top e_i\|$。若有 $k$ 个，则在其张成子空间上 $H_s^2$ 的压缩迹至多 $k C_2^2 |J|^2$。至少一半的压缩特征值至多 $2 C_2^2 |J|^2$，由极小极大式及 (4) 得 (5)。

## 将区间换成密度

现给所选 $[t,2t]$ 中每枚原根 $\gamma_i$ 在 $y$ 坐标上分配 $\gamma_i$ 份质量，$v=ty$。沿用[背景主块的降幅](pairlaw.md#两个相反符号的方向)，按未加背景的逼近根表顺序取对应的 $\alpha_i$，则
$$
                  \sum_i|\gamma_i-\alpha_i|\le R_w+o(1).
$$
这里固定的原根只有有限多枚，逼近根与它们按序收敛。落在 $[t/2,3t]$ 外的 $\alpha_i$ 对应的原质量和至多 $C(R_w+o(1))$，将这些原质量均匀铺在 $[1,2]$，对数位移有界。

对其余每枚，用区间 $[y_i-h_i,y_i+h_i]\subset[1/4,4]$ 接收该枚的质量。可同时安排接收分配，使所得密度至多为数值常数。事实上以所有端点切分实线，将源到子区间的分配写作二分图流，每个源总量 $\gamma_i\le2t$，每个子区间接收上限为 $C_3$ 乘区间长，允许连边恰为包含关系。任意一组源的可用区间并逐连通分量应用 (5)，总容量足够。由最大流最小割定理即有这样的分配，在每个子区间内均匀接收。

每一枚对应的对数位移至多 $C(|\gamma_i-\alpha_i|/t+h_i)$。由 (3)，总平方费用至多
$$
       C\sum_i|\gamma_i-\alpha_i|
             + C t \sum_{t/2\le\alpha_i\le3t} h_i^2
            \lesssim q/t+o(1).
$$
分配支在固定紧区间，对所选各根取弱极限，保留密度上界和费用。把区间坐标换成 $v$，再对二进带分开构造，端点只算一次。各带的目标区间有界重叠，任意 $[t,2t]$ 只涉及有界数目的源带。故得到 (1)，同位置多枚原根的核取其平均即可。
