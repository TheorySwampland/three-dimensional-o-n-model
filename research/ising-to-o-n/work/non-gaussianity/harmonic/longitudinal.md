# 极点实场的纵轴与横轴有同一高模增益

**研究推导，待复核。** 用[空轴高空间模式](axis.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。写 $P=I-vv^{\mathsf T}$，$\mu_h$ 为单层按 $e^{h\cdot M}$ 倾斜归一的概率，$H=\eta|h|$。固定任意 $L<\infty$，允许
$$
                     H\le L\sqrt{\log(1/\eta)} .
$$
不要求读出的颜色方向与实场正交。下文的常数可在 $L$ 固定后取格距充分小。

## 结论

取偶数 $p\ge2$，取[逐胞投到主磁窗](cell.md#低空间模式与一层内部的符号簇)的投影 $F$，胞的相对大小为 $\delta=p^{-\theta}$，$\theta>0$ 固定且充分小。置 $D=I-F$。记 $Y^e$ 表任意确定单位方向 $e$ 的一轴读数。则有 $c>0$ 满足
$$
 \boxed{\quad
    \begin{aligned}
       \big\|\mathbb E_{\mu_h}(D Y^e)^{\otimes p}\big\|_{\rm F}^2
           &=\mathbb E_{\mu_h^{\otimes2}}\langle DY^e,D(Y')^e\rangle^p
                            \le (C e^{C H} p^{1-c})^p
                       &&(p\le\eta^{-21/10}),\\
       \big\|\mathbb E_{\mu_h}(P Y^e)^{\otimes p}\big\|_{\rm F}^2
                            &\le (C p)^p
                       &&(\text{全部 }p).
    \end{aligned}
     \quad}                                                         \tag{1}
$$
只有第一式需要 $p$ 的上限。两根轴的余模式可接任意确定的层间空间收缩 $A$。若两份独立层的场分别为 $h,h'$，满足同样的 $H,H'$ 上限，则由张量 Cauchy，
$$
   \big\|\langle DY^e,A P(Y')^{e'}\rangle\big\|_p
                    \le C e^{C H} p^{1-c/2}\qquad(p\le\eta^{-21/10}).
                                                                    \tag{2}
$$
第二层的 $P$ 可换成 $P$ 内的任一正交投影，第一层也可在 $D$ 内再投影。两层均用 $P$ 时，右边用 $Cp$，对全部阶成立。

## 同号与异号的区别

转动至 $h=t e_1,\ t\ge0$，写 $m_t=\mathbb E_{\mu_h}Y^1$，$G_t$ 为第二轴的协方差，$C_t$ 为第一轴的中心协方差。用[横向比较 (3)、(5)](strong.md#一张有限图上的比较)的 $R_t=G_t-C_t$ 及零场亏损矩阵 $B$，
$$
           0\preceq R_t\preceq t^2 B,\qquad
         v^{\mathsf T} B v=\eta^4,\qquad
                 \|B\|_{\rm F}\lesssim\eta^{2+\zeta/2}
$$
其中 $\zeta>0$ 固定。第一式由同页单调性，对一切 $t$ 成立。由[横向平方和 (1)](../larger/transverse.md#结论)和该页比较，
$$
 \|G_t\|_{\rm F}\lesssim e^{C H},\quad
      \|R_t\|_{\rm F}\lesssim H^2\eta^{\zeta/2},\quad
      \|m_t-tv\|\lesssim H^3\eta^{\zeta/4}.
                                                                    \tag{3}
$$
末式因 $m_t/t=G_t v$，故 $(m_t/t)'=-R_t v/t$，而 $\|R_t v\|\le t^2(\|B\|v^{\mathsf T}B v)^{1/2}$，积分即可。旋转给 $m_t/t=G_t v$，在零点取连续延拓。

第一式还可改为 $\|G_t\|_{\rm F}\lesssim1$。事实上[非负窗的比较 (2)](strong.md#一张有限图上的比较)中的常数可取 $C e^{C H}$，由其证明在纵向导数中用 $G_t(g,g)\lesssim e^{C H}K(g,g)$ 即得。对 $G_t$ 的非负列外积分解用[该页 (6)](strong.md#两次正分解)，
$$
      \|G_t\|_{\rm F}^2
       \le \|G_t\|_{\rm F}\{\|K\|_{\rm F}+
                                    C e^{C H}H^2\eta^{\zeta/4}\} .
$$
因 $H\le L\sqrt{\log(1/\eta)}$，大括号一致有界。

写 $z=(Y^1+\mathrm iY^2)/\sqrt2$，以圈号表示减去 $\mu_h$ 均值。在[中心化单腿 (1)](../largefield/center.md#中心化单腿)的实稳定多项式中，用正数 $b$ 把 $z^\circ$ 换为 $b z^\circ$，把 $-\bar z^\circ$ 换为 $-b^{-1}\bar z^\circ$。二次项同号时绝对值是 $b^{\pm2}R_t(i,j)/2$，异号时是 $(G_t+C_t)(i,j)/2$。因此所有二次项绝对值都受逐项非负核
$$
                J=G_t+(b^2+b^{-2})R_t
$$
支配。这里 $R_t$ 的逐项非负及 $|C_t(i,j)|\le G_t(i,j)$ 亦见所引中心化单腿。取 $r=\eta^{-a}$，其中 $0<a<\zeta/8$，则在 $1/r\le b\le r$ 上 $\|J\|_{\rm F}\lesssim1$。

令复变量 $w$ 满足 $1/r\le |w|\le r$，取
$$
       V(w)=\frac{w z-w^{-1}\bar z}{\mathrm i\sqrt2},
       \qquad V(e^{\mathrm i\phi})=Y^1\sin\phi+Y^2\cos\phi.
$$
在中心化单腿的行和估计和[映射求和](../largefield/center.md#同一图或两份独立图上的重叠)中取 $b=|w|$，展开每根腿时尚有的系数模至多一。因此任意 $j\ge1$ 都有
$$
        \big\|\mathbb E_{\mu_h}(V(w)^\circ)^{\otimes j}\big\|_{\rm F}^2
                                       \le (C j)^j .
$$
确实对任一选择的 $j$ 根带号荷，取 $J$ 的正超特征列，使特征值至多 $\|J\|_{\rm F}+1$。按该列给行和上权，平方后逐标号求和，每个剩下的有向圈长至少二，由 $J$ 的二范数付费。有至多 $j^j$ 个映射，荷符号的 $2^j$ 项用三角不等式。复共轭不影响这个平方估计。

由 (3)，$\|P\mathbb E_{\mu_h} V(w)\|\lesssim r H^3\eta^{\zeta/4}\lesssim1$。对张量先投影再添回均值，按二项式求和，得
$$
       \big\|\mathbb E_{\mu_h}(P V(w))^{\otimes p}\big\|_{\rm F}
                   \le(C\sqrt p)^p\qquad(1/r\le |w|\le r).         \tag{4}
$$
因 $e$ 总可置于第一、第二轴的平面，实角上已得 (1) 第二式。

## 横轴估计所用常数

先对 $e\perp h$ 证明 (1) 第一式。下面具体说明[空轴的增长阶数 (1)](axis.md#参考律的高阶矩)在本页略宽范围内的常数。令 $s=1/p$，$\delta=s^\theta$。只需处理 $p\ge \exp(A(1+H))$，其中 $A$ 固定充分大。否则 (4) 直接可用，放大 (1) 中的 $C$ 即可。

* [去符号表的几何界 (3)](axis.md#一张表的几何界)仍成立，所有随机系数 $U_*$ 的任意固定倍 $p$ 阶范数上界改为 $C e^{C H}$，常数可依赖该倍数。因为 $s\log\mathbb E e^{B_g/s}\le C e^{C H}$，原证明只取有限次幂并对盒作一次求和。若 $\delta R<1$，投影可取恒等，结论直接成立。
* 在[两种列的二次型 (4)](axis.md#两种列的二次型)中，所用零场亏损和几何估计不依赖 $H$，且 $\tau\le\delta$，因为 $\eta\le p^{-10/21}$，$\theta$ 充分小。[横向二次型用零场矩阵控制](../duplicate/shell.md#构造上界)时，由刚说明的 (3) 后的非负窗比较，将原系数改成 $C e^{C H}$ 即可。这里已把 $1+H^2$ 吸收到指数。因此原二次型界及迹界仍成立，随机系数保留前项的阶数。
* 对[非负列的一次偏差 (5)](axis.md#矩与符号)，继续用 $g,Fg,\ell(g),H(g)$，其中 $H(g)$ 仅在本项表示该页二次型。取其中的 $\alpha=1/100$，$\theta\le1/300$。先把两根读数同除以
  $$
               J_g=C e^{C H}\sqrt{\ell(g)} .
  $$
  这样方差至多一，$Fg$ 的读数亏损四次根上界为 $e=C\eta\delta^{-3}$。确实主窗横向四阶累积量绝对值由[实轴累积量 (1)](../continuation/response/ising.md#单层与实场)一致控制为 $O(\eta^4)$，再用[胞列与主窗比较](cell.md#扣掉每胞的局部投影)。可略去零列。
  在[反正切估计 (1)](../onset/arctan.md#有号实场)取 $\epsilon=1/6$ 和相反的参数，绝对值为
  $$
          J_g\sqrt{p/H(g)}\le C e^{C H}p^{(1+\alpha)/2}
                         \lesssim p^{0.51}.
  $$
  最后一步选足够大的 $A$。因 $e\lesssim p^{-0.46}$，参数不超过 $C e^{-7/6}$，误差 $O(p^{1.02} e^{1/12})=O(p)$。故单列 $2p$ 阶估计保留。需要 $2p$ 的固定倍也相同。

继续[大簇、小簇合并](axis.md#矩与符号)，所有余下步骤只付固定次幂，故对 $e\perp h$ 得 (1) 第一式。胞的大小仍从 $p$ 决定，矩阶替成 $2p$ 同样成立，因上面估计都允许固定倍数。

## 在短弧上改变实场

若 $w=e^{\mathrm i\phi}$，$|\phi|\le\eta^2$，把真实场 $t e_1$ 改成
$$
      h_0=t\cos\phi\,(e_1\cos\phi-e_2\sin\phi),
$$
则 $V(w)$ 是空轴读数，原场只须另加大小 $t\sin\phi$ 的该轴源。沿此轴主窗的方差至多一，因实场图按旋转有 $G_{|h_0|}(v,v)=m_{|h_0|}^{\mathsf T}v/|h_0|\le1$，零场用连续性。由次高斯界，$d\mu_h/d\mu_{h_0}$ 的二阶范数至多 $e^{C t^2\sin^2\phi}=O(1)$。故在两份独立层上用 Cauchy，再用刚证明的空轴 $2p$ 阶估计，
$$
          \big\|T(w)\big\|_{\rm F}^2
             \le \big(C e^{C H} p^{1-c}\big)^p,\qquad
       T(w)=\mathbb E_{\mu_h}(D V(w))^{\otimes p}.
                                                                    \tag{5}
$$
仅在实角上用了两份独立层以提取平方范数。

## 环域内的插值

设 $b_0=\eta^2$。从环域 $1/r<|w|<r$ 挖掉实角短弧 $\{e^{\mathrm it}:|t|\le b_0\}$。在所得区域用调和函数
$$
      J(w)=\tfrac12\log r-\frac2r+\tfrac12\log |w|
                 -\frac1{2 b_0}\int_{-b_0}^{b_0}\log|w-e^{\mathrm it}|\,dt .
$$
它在两圆周上非正，因为外圆上的距离至少 $r-1$，内圆上至少 $1-1/r$。在短弧上连续延拓且至多
$$
                 J_*=\tfrac12\log r+\log(1/b_0)+C
$$
由弦长与角差的比较积分即知。整个单位圆周上 $J\ge\frac12\log r-2/r-\log2$，故 $J/J_*$ 在单位圆有固定正下界。

张量 $T(w)$ 的每个元为 Laurent 多项式。由 (4)，全环域上 $\|T(w)\|_{\rm F}^2\le U=(C p)^p$。以 $V$ 记 (5) 的上界，可假定 $V<U$，否则直接用 (4)。在挖去短弧的区域，对次调和函数
$$
         \log(\|T(w)\|_{\rm F}^2/U)
                    +\log(U/V)\, J(w)/J_*
$$
用最大值原理，得整个单位圆上的 $\|T(w)\|_{\rm F}^2\le U^{1-\kappa}V^\kappa$，其中 $\kappa>0$ 固定。这证明 (1) 的第一式，缩小 $c$ 即可。这里短弧随格距缩短，必须同时令环域的对数宽度增长。若只在固定环域使用 (4)，调和测度的下界会趋于零。
