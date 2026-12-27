# 任意多枚弱起腿以后的末图磁行

**研究推导，待复核。** 任意有限零场球面铁磁图，固定整数 $N\ge2$，允许确定半径。沿用[一条普通桥的行](density.md)。设 $k\ge1$，取非负起窗 $y_1,\ldots,y_k$ 及共同的非负终窗 $f$。在同一份图上开 $k$ 条指定普通桥 $y_j\to f$，共同扣量，假定总质量严格正，按其自身质量归一取期望。记
$$
   P_i=f_i V(i,f),\qquad B_i=f_i\mathbb E V_*(i,f),\qquad
          \lambda=\gamma_1(f,f),\quad U=V(f,f),
          \qquad \theta_k=\frac{2}{k(k+1)} .
$$
$\gamma_j(h,f)$ 是[两荷源的倒根](pencil.md)；同窗实场配分的因子为 $1+\gamma_j(f,f)t^2/2$。星号是全部指定桥读完的余图。

## 结论

逐项 $0\le B_i\le P_i$，且对任一非负窗 $h$，
$$
   \boxed{\begin{aligned}
      0\le V(h,f)-\mathbb E V_*(h,f)
                &\le\sum_{j\le k}\gamma_j(h,f),\\
      0\le h\le f\quad\Longrightarrow\quad
          \mathbb E V_*(h,f)&\ge c V(h,h)/k .
   \end{aligned}}                                                   \tag{1}
$$
对任意 $0<\epsilon\le1/2$，
$$
     \boxed{\qquad
        \sum_{B_i\le\epsilon P_i}P_i
                   \le C \min\{k U,k^{5/2}\lambda\}
                                           \epsilon^{1+\theta_k}.
         \qquad}                                                    \tag{2}
$$
于是 $P$ 对 $B$ 绝对连续。$1\le p<2+\theta_k$ 时有
$$
   \boxed{\quad
       \sum_{P_i>0} B_i\big[(P_i/B_i)^p-1\big]
            \le C\frac{\min\{k U,k^{5/2}\lambda\}}{2+\theta_k-p}.
     \quad}                                                         \tag{3}
$$
特别地二次矩的超额至多为 $C k^3 U$。常数与图及 $k$ 无关。给定多条普通桥的真实交错前缀后，可对全部尚未结束的活动点及共同终窗在当前图上逐份代入。没有要求这些活动点相互分离，也不要求这份共表质量与独立乘积可比。

## 同一负荷窗上的交错

在 $Z(p,f)=\langle e^{z_p+\bar z_f}\rangle$ 中仅对第一类源沿 $y_1,\ldots,y_k$ 各求一次导数，再置 $p=xh$，记作 $Q_k(x)$。由[全部负腿取同一终窗](../traceaxis/exchange.md#全部负腿取真实终点窗)，
$$
        Q_k(0)=\frac1{k!}
          \left\langle \left(\prod_{j=1}^k z_{y_j}\right)\bar z_f^{\,k}\right\rangle,
     \qquad
         Q_k'(0)/Q_k(0)=\mathbb E V_*(h,f).
$$
$Q_k(0)$ 就是原共表质量。沿[两荷源的稳定多项式](../../continuity/cone-source.md#两个独立荷源及定向作用)逼近，固定第二源为 $f$ 后第一源有非负系数且实稳定。每加一枚导数，在 $x$ 上的非正实根交错。具体地，新旧多项式之比是常数加非负留数的简单分式，实正轴非负，故沿根模倒数降序有 $\gamma_j^{\rm 旧}\ge\gamma_j^{\rm 新}\ge\gamma_{j+1}^{\rm 旧}$，见[同向单腿交错](../traceaxis/tilt.md#与普通源相同的交错)。沿途的常数项为正，由共表展开或缩去部分标号后仍有非零项可知。对多项式在零处的一阶对数导数用倒根和，经过 $k$ 步最多损失原前 $k$ 枚的和。过逼近极限即得 (1) 首行。

在 $h\le f$ 时由[逐根单调](spike.md#由同轴恢复两轴)，同窗倒根 $\rho_j=\gamma_j(h,h)\le\gamma_j(h,f)$。因此 $\mathbb E V_*(h,f)\ge\sum_{j>k}\rho_j$。这里只需先在多项式中保留任意有限段尾根，然后放开。写 $V=V(h,h)>0$，实场磁化
$$
      m(t)=\partial_t\log\langle e^{tX_h}\rangle
                    =\sum_j\frac{t\rho_j}{1+t^2\rho_j/2}.
$$
有限图的有界性排除一次指数项，即 $\sum\rho_j=V$。由于 $m$ 不减，在 $t=V^{-1/2}$ 及 $T=6k V^{-1/2}$ 有
$$
       \tfrac23\sqrt V\le m(t)\le m(T)
                     \le 2k/T+T\sum_{j>k}\rho_j .
$$
这证明 (1) 次行，可取 $c=1/18$。同样论证把 $t$ 换成 $\rho_1^{-1/2}$，$T$ 取 $t$ 与 $6k\sqrt{\rho_1}/V$ 的较大者，还给出 $\sum_{j>k}\rho_j\gtrsim V\min(1,V/(k\rho_1))$。

## 低末图响应的子窗

取 $h=f\mathbf1_{\{B_i\le\epsilon P_i\}}$，$A=V(h,f)>0$。由 (1)，
$$
       V(h,h)\le 18 k\epsilon A,\qquad
           \sum_{j\le k}\gamma_j(h,f)\ge(1-\epsilon)A .
$$
Cauchy 立即给 $A\le 18k U\epsilon$。另一方面
$M=\sum_j\gamma_j(h,f)^2\ge A^2/(4k)$，由[两种荷源的斜率 (1)](../frame/slope.md#结论)，
$$
         A^3/(8k^{3/2})\le M^{3/2}
             \le32 V(h,h) A\, d_{h|f}
             \le C k\epsilon A^2\lambda .
$$
所引斜率证明只用两枚轴上的荷源稳定和实场方差，亦适用于 $N=2$。合起来已有 (2) 去掉 $\epsilon^{\theta_k}$ 的版本。

要补上此因子，取 $j=k+1$。在[独立抽取的无碰撞表示](../duplicate/interpolate.md#同一对窗的无碰撞概率)里，前 $k$ 个原子在除以 $A$ 后合计至少 $1-\epsilon$。因此 $j$ 次抽取互异的事件至少有一次离开这些原子，故
$$
    j\epsilon\ge\frac{\langle z_h^j\bar z_f^j\rangle}{j! A^j}
       \ge j!\,c^{j^2}\left(1+\frac{d_{h|f}d_{f|h}}{A^2}
                                     \right)^{-j(j-1)/2}
$$
由[两端的高荷下界 (1)](ghost.md#结论)。取 $\theta_k$ 次幂，因 $j^2\theta_k\le4$，得到绝对常数 $c_0>0$ 使
$$
                1+C k\epsilon\lambda/A
                      \ge c_0\epsilon^{-\theta_k}.
$$
若 $\epsilon^{\theta_k}\le c_0/2$，则 $A\lesssim k\lambda\epsilon^{1+\theta_k}$。否则原来的两份估计已足够。由 $\lambda\le U$ 即得 (2)。

在 $B_i/P_i\le1/2$ 的部分按 (2) 逐二进档求和；其余部分的 (3) 左侧每项至多为 $C(P_i-B_i)$，全部差的和由 (1) 至多为 $k\lambda$。这给出 (3)。
