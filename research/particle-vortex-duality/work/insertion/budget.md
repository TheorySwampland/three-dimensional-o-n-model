# 可移动中性点阵的联合压强

**研究推导，待复核。** 沿用[面积阶点阵](../current/array.md#条件与结论)中的原齐次 GG、$J_N$ 和逐点定标，单位磁通 $2\pi$，$t_N\to t\in\mathbb R$。取有内点的闭立方 $D\subset\mathbb R^3$。每个长度 $L$ 在 $LD$ 内的 $d$ 盒中心放置 $n$ 对点，每对由 $+1$ 的 $x_j$ 与 $-1$ 的 $y_j$ 组成。所有 $2n$ 个位置互异，$q=\sum_j(\delta_{x_j}-\delta_{y_j})$。允许两种取法，固定 $\lambda>0$。

* 取所有 $0\le n\le\lfloor\lambda L^2\rfloor$，用 $\mathscr K$ 表 $D^2=D\times D$ 上质量至多 $\lambda$ 的正测度。
* 只取 $n=\lfloor\lambda L^2\rfloor$，$\mathscr K$ 改为质量恰为 $\lambda$ 的正测度。

用 $\Xi_q$ 记除以真空配分并乘点乘子的正测度。对每份点阵、每种配对都取这份测度并求和，记合成的未归一积分为 $\mathcal W_L$。点对是否另排号均可，也可对每张表乘任意正权，只要求其对数绝对值一致为 $o(L^3)$。令
$$
   \Gamma_L=L^{-2}\sum_{j=1}^n\delta_{(x_j/L,y_j/L)},\qquad
      Y(F)=L^{-3}J_N(F(\cdot/L)),\qquad
             \partial\gamma=(\mathrm{pr}_1)_*\gamma-(\mathrm{pr}_2)_*\gamma .
$$
$\partial$ 用流出为正。先在每层取任意无恒源的偶正方周期热力学聚点，再令 $N,L\to\infty$，相对速度不限。也可逐 $L$ 先取连续分离极限。

## 结论

记 $G=G(t,\cdot)$ 和 $A=A(t,\cdot)$ 为[三向物理恒源压强及共轭](../convex/constant.md#结论)。$\log\mathcal W_L[1]=o(L^3)$。按自身归一后，$(\Gamma_L,Y)$ 在 $\mathscr K$ 的弱拓扑与强缓增分布拓扑之积上有速度 $L^3$ 的好大偏差原理，率为
$$
 \boxed{\quad
      I(\gamma,v)=\begin{cases}
             \displaystyle\int A(v),&
                   v\in L^2,\quad\operatorname{div}v=\partial\gamma,\\
             +\infty,&\text{其它}.
                 \end{cases}
 \quad}                                                            \tag{1}
$$
因此对于任意连续的配对权 $W\in C(D^2;\mathbb R)$、实光滑紧支 $F$，
$$
 \boxed{\begin{aligned}
  P_\lambda(F,W)
       &=\lim L^{-3}\log\mathcal W_L[
                  \exp\{L^3Y(F)+L\textstyle\sum_j W(x_j/L,y_j/L)\}]\\
       &=\max_{\gamma\in\mathscr K,v}
              \{\langle F,v\rangle+\langle W,\gamma\rangle-I(\gamma,v)\}\\
       &=\inf_{\phi\in C_c^\infty(\mathbb R^3)}
               \left\{\int G(F+\nabla\phi)
                       +\lambda\,T\big(W(x,y)+\phi(x)-\phi(y)\big)\right\}.
 \end{aligned}}                                                    \tag{2}
$$
第一种取法 $T(H)=\max(0,\max_{D^2}H)$，第二种取法 $T(H)=\max_{D^2}H$。当 $W(x,y)=\psi(x)-\psi(y)$ 时，两者同为 $\operatorname{osc}_D(\psi+\phi)$。公式只按 $L^3$ 的体积主项计费，未断言不同配对在下一级别的概率等价。

## 闭集上界

可选的点位数 $O_D(L^3)$，带号、配对及排序后的表总数至多 $\exp(C L^2\log L)$。由[逐点的实源上界 (3)](../current/array.md#每枚荷只付固定常数)和该页的指数紧性，在空间 $\mathscr K\times\mathcal S'$ 仍有未归一的指数紧性。逐表压强上界的 $\phi=0$ 形式对所有表一致，否则逐 $L$ 挑选违反的表并以 $\mathscr K$ 的紧性取弱收敛子列，即违反[大胞上界](../current/array.md#大胞上的恒源代价)。同一指数 Markov 上界和有限覆盖给闭集上的费用下界 $\int A(v)$，在 $L^2$ 外为无穷大。精确恒等式 $\operatorname{div}Y=\partial\Gamma_L$ 强制 (1) 的散度条件。这一条件闭，$\int A(v)\ge\|v\|_2^2/(2c_e^2)$ 的水平集在强分布拓扑紧，故为好率。这里只用 $k=O(L^2)$，不假定每张表都满足局部面积增长。

## 光滑正负边际的恢复

给定可行对 $(\gamma,v)$，只考虑 $\int A(v)<\infty$。可把 $D$ 的中心取为原点。先用 $s<1$ 作内缩
$$
             v_s(x)=v(x/s),\qquad
          \gamma_s=s^2[(x,y)\mapsto(sx,sy)]_*\gamma .
$$
这样 $\operatorname{div}v_s=\partial\gamma_s$，且 $\int A(v_s)=s^3\int A(v)$。需要固定总数时，把少掉的质量加在 $D$ 的内部对角线上，散度不变。用半径远小于 $(1-s)\operatorname{diam}D$ 的光滑紧支概率核，给 $v_s$ 卷积一次，给 $\gamma_s$ 的两个位置分别独立卷积。此操作保持散度约束，且由 Jensen 不增费用。先取 $s$ 近一再取卷积半径小，得到与原来任意接近的可行对 $(\gamma',v')$。边际密度有界，支在 $D$ 内部。此常数可依赖逼近精度。

下面对**固定的** $\gamma'$ 构造整列离散点阵，具有[面积增长 (1)](implant.md)。把 $D$ 分成边长相当于 $L^{-1/4}$ 的小立方 $D_i$。将 $L^2\gamma'(D_i\times D_j)$ 向下取整，再给一部分矩形各加一，使总数等于 $\lfloor L^2\gamma'(D^2)\rfloor$。只需在原来有非零小数部分的矩形上加一。共有 $O_D(L^{3/2})=o(L^2)$ 个矩形，故便于弱收敛。每个 $LD_i$ 中的正负点数之和至多
$$
        C_{\gamma'} L^{5/4}+O_D(L^{3/4})
$$
由两个边际的密度上界和每行每列的取整误差。取步长为 $d$ 整数倍且约 $c L^{1/3}$ 的共同稀子网，每个 $LD_i$ 可容纳至少 $c_D c^{-3}L^{5/4}$ 个中心。固定 $c>0$ 充分小即可装下全部点并按矩形计数配对。于是 $\Gamma_L\rightharpoonup\gamma'$，每半径 $R$ 的球内点数至多
$$
              C_{\gamma'}(1+R^3/L)\ \wedge\ C_\lambda L^2
                                  \le C'(1+R^2).
$$
这给所需的局部面积增长。无需在取整后重排点位来保证电中性。

在 $(\gamma',v')$ 的任一邻域，只用上面**一份**积分，由[真实下界 (2)](implant.md#结论)和指数紧性给未归一的下界 $-\int A(v')$。让逼近精度上升即可证明对原开集的下界。此处未要求任一固定弱极限的所有实现都有最佳代价。取对角线上的 $\gamma$ 及 $v=0$ 得最小值零，完成 (1) 和总质量的结论。

## 以一份势作优化

由 (1) 及固定窗所有实倍的指数上界，截去大读数得到 (2) 的第二行，强制二次下界保证最大值达到。最后一行可直接在
$$
        X=L^2(\mathbb R^3;\mathbb R^3)\oplus C(D^2)
$$
上证明。$Q(F,W)=\int G(F)+\lambda T(W)$ 有限连续凸。按质量取法，第二项是 $\mathscr K$ 的支撑函数，故其共轭是这只紧凸集的指示函数。第一项的共轭是 $\int A(v)$。沿所有 $(\nabla\phi,\phi(x)-\phi(y))$ 的线性空间取 $Q$ 的下确界，仍是有限连续凸泛函。上面由 $Q$ 本身控制，下面即使在固定质量时也有 $\lambda W(x_0,x_0)$，用任一固定 $x_0\in D$。共轭只在该线性空间的零化子上有限，即正好 $\operatorname{div}v=\partial\gamma$。取双共轭得 (2)。
