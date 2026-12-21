# 让同尺度的真实荷二轴值进入四阶估计

沿用[普通磁化率的增长纪录](record.md)中的三维零场最近邻 XY、自由态、$\beta_\chi$、$A_n,V_n,w_n,d_R$ 和 $\eta$。先读[时间积分](response.md)。用三处分开的磁窗，轮换其中两处作普通链的目标，就能在误差项的两个荷二读数中保留一个**未平滑**的轴值。证明不需控制更早各层的荷二总和。

## 结论

只对待测半径 $R=2^n$ 要求
$$
        X_s/X_R\le C_0 (s/R)^\rho\qquad (1\le s\le R),\qquad
        3/2-\eta\le\rho\le2,\quad 0<\eta<1/2 .
$$
取 $L=128$。对每个 $r=2^j\le R$，
$$
 \boxed{\quad
  1\le C\left[
    \frac{g(r)}{a_R}d_{LR}+
    \frac{\sqrt{w_n}}{A_n}\sum_{i=0}^j A_i V_i
                     +\frac{X_r}{X_R}\sqrt{w_n} V_n\right].
 \quad}                                                              \tag{1}
$$
若 $\rho=3/2+\sigma$、$\eta<\sigma\le1/2$，则
$$
        \boxed{\quad d_{LR}\ge
          c(1+\sqrt{w_n}V_n)^{-(3/2-\sigma)/(\sigma-\eta)}.\quad}      \tag{2}
$$
两式常数只依赖模型、$C_0$ 及指数参数。

因此在所有方差规范磁场子列极限满足 Wick 分解的假设下，沿任意这样严格增长的纪录列，
$$
                  w_n V_n^2\longrightarrow\infty .                    \tag{3}
$$
即便不规定次幂衰减速度，$w_n\lesssim V_n^{-2}$ 在其中一个无穷子列上成立也足以得到非高斯重构子列。与[同窗式 (2)](record.md#结论)相比，这里用放大窗的 $d_{LR}$，仍对原半径的未平滑荷二二点本身给出限制。

## 两种终点和一个共同停止

在充分大的有限自由盒取三个测试 $f_0,f_1,f_2$，分别为 $32Re_1,64Re_1,96Re_1$ 加 $Q_R$ 的指标，用 $S=Q_R$ 作标记窗，令 $f=\mathbf1_{Q_{LR}}$。记 $m_x^i(p)=F_{xf_i}(p)$，略去 $p$ 表示初态。$\{i,j\}=\{1,2\}$ 时，$i$ 指被削弱的一腿，$j$ 指换入的终点。记 $D(f)$ 为[时间积分式](response.md)的未归一化四阶量。

于 $S$ 上三种 $m_x^k$ 均与 $X_R$ 可比，常数虽可依赖固定倍率，仍与 $R$ 无关。事实上在全格，纪录条件排除 $X_R$ 的一半质量都留在半径 $\delta R$ 以内，$\delta>0$ 足够小。故 $g(\lfloor\delta R\rfloor)\gtrsim a_R$，又 $g(\lfloor\delta R/2\rfloor)\lesssim a_R$。轴对数凸性把下界传到固定倍数 $R$，再用一范数位置下界。固定 $R$ 后在充分大有限盒保持这些比较。

对每个 $x\in S$ 先在 $R_{f_0x}$ 的普通链上同时观察 $m_x^1(p),m_x^2(p)$，直到任一项首次降到自身初值的 $\theta=3/4$。若未达到就读到终止。终态半径为 $s$，由两枚同址的负 $x$ 标签等权，
$$
 R_{f_0x}[m_x^i(s)]=\tfrac12 H_{f_0 f_i}(x)\le\tfrac12 m_x^0m_x^i .
$$
故达到阈值的质量至少是 $m_x^0/3$。在此事件上，两项下降量之和至少为 $c X_R$。记 $A(p)=\{x\in S:\,m_x^k(p)\ge\theta m_x^k,\ k=1,2\}$。对 $x$ 求和，在每个时间切口把终点 $x$ 换成 $f_j$，由[换终点公式](response.md#时间与换终点)得到
$$
 R^3 X_R^2\lesssim
 \sum_{(i,j)=(1,2),(2,1)}
 R_{f_0 f_j}\!\left[\int
     \sum_{x\in A(p)}\frac{F_{yx}(p)}{m_y^j(p)}
                 \partial_{q_y}m_x^i(p)\,dt\right],
 \qquad y=I_t .                                                      \tag{4}
$$
达到阈值后若有相等区间，导数非负，保留相等时刻仍为上界。

在当前 $A(p)$ 上 $m_u^j(p)\gtrsim X_R$。如[移动点的比较](response.md#用当前图传播到移动点)，用剩余图的极大值原理及 $G^p\le G$，将 (4) 中的被积量控制在
$$
 \frac C{X_R}
 \left[g(r)\,\partial_{q_y}F_{ff}(p)
       +\max_{u\in S}\sum_{x\in S:\,|x-u|<r}G_{ux} H_{xf_i}(y)\right].
$$
具体地，远处将 $\sum_{x\in S}\partial_{q_y}m_x^i$ 扩大至 $\partial_{q_y}F_{ff}$，近处用单点导数上界。导数非负，第一项的路径测度可由 $R_{f_0 f_j}$ 放大至 $R_{ff}$。第二项的时间积分只用 $R_{f_0 f_j}$，在 $y$ 的停留均值恰为 $H_{f_0 f_j}(y)/2$，由[同点切开](response.md#时间与换终点)换一条端腿即可。因此
$$
 \begin{aligned}
 R^3 X_R^2\lesssim &\ \frac{g(r)}{X_R}D(f)\\
 &+\frac{1}{X_R}
 \sum_{(i,j)=(1,2),(2,1)}\sum_y H_{f_0 f_j}(y)
     \max_{u\in S}\sum_{x\in S:\,|x-u|<r} G_{ux} H_{xf_i}(y).
 \end{aligned}                                                       \tag{5}
$$
固定 $R$ 先取自由极限。此后 $(i,j)$ 固定。

## 至少一对外腿完全远离 $y$

记 $b=\sqrt{k(R)}$，$B=b_R=R^{-3/2}V_n$，故 $b\le B$。先取 $|y|\le 256R$，把每个窗口沿三轴各扩大至原中心加 $Q_{10R}$。这四个扩大窗互不相交。

* 若 $y$ 不在 $f_0,f_j$ 的扩大窗内，每根对应的普通腿距 $y$ 至少 $8R$。[逐腿反射 (1)](../../large-charge/pointmirror.md)给 $H_{f_0 f_j}(y)\lesssim R^3 X_R b$。另一项用[近腿求和 (7)](record.md#在窗内及附近)得 $H_{x f_i}(y)\lesssim X_R b_{\max(1,|x-y|)}$。证明中只把 $8R$ 改成一个更大的固定倍率。因此 (5) 第二行这一部分除以 $R^3 X_R^2$ 后至多是 $C(\sqrt{w_n}/A_n)\sum_{l\le j_r} A_lV_l$，其中 $j_r=\log_2 r$。
* 若 $y$ 位于上述两个扩大窗之一，则 $x$ 与 $f_i$ 的外腿距 $y$ 均至少 $8R$，所以 $H_{xf_i}(y)\lesssim X_R b$。另有 $H_{f_0 f_j}(y)\lesssim R^3 X_R B$，再用 $\sum_{|x-u|<r}G_{ux}\le X_r$。标准化后至多是 $C (X_r/X_R) \sqrt{w_n}V_n$。

若 $D\le |y|<2D$ 且 $D\ge256R$，由[平滑尾界 (5)](record.md#两尺度式)及逐腿反射，两对的单个端点项都至多为
$$
             C (R/D)a_R\,\min\{b,(R/D)B\}.
$$
求和时
$$
  \sum_{D\ge256R} (D/R)\min\{b^2,(R/D)^2 B^2\}
       \le C b B ,
$$
因为在 $D/R=B/b$ 两侧分别用第一和第二项，按二次幂求和。故远区标准化后也至多是 $C(X_r/X_R)\sqrt{w_n}V_n$。连同 $V(f)\asymp R^3 X_R$，即得 (1)。取截断距离与[同窗优化](record.md#取截断距离)相同，只把 $V_n^2$ 替换成 $\sqrt{w_n}V_n$，不足一时把 (4) 中全部点都作为远区并用 $G\le1$。这就证明 (2)。

(3) 仍允许两个量同时缓慢发散，或在未达到普通增长条件的尺度上大幅波动。没有从此式推出临界荷二盒和有正幂增长。
