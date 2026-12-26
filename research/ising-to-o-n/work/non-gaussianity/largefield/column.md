# 真实首达点的端点概率在横向报告中按平方密度保持

**研究推导，待复核。** 用[首达和终点的全色报告](prefix.md)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点及该温度的周期热力学极限、W、可积二荷纪录和共同子列。下文把一份末图报告的结论转成首达时**当前图**的估计。两者会同时出现，先固定终窗，不假设从当前图继续走时未标记的二点已是初图二点。

## 两种试验

在距首达面至少 $cR$ 的未动侧格盒 $D$ 记 $n=R^3$，$Y_i=\sqrt{2/(n g_R)}s_i$。固定一根轴 $e$，令 $f_i=1/\sqrt n$ 于 $D$，实际桥终窗即 $Y^e(f)$ 的系数。用 $X=\sqrt2s_y$ 表首次到面的活动端。给定实际入步前缀 $\omega$，当前图 $q$ 是刚扣完它的图。记
$$
   k_i=\langle X^eY_i^e\rangle_q,\qquad
             a=\sum_i f_i k_i,\qquad p_i(0)=k_i/a .
$$
$\omega$ 先按真实 $w\to f$ 桥的前缀边缘抽取，即以 $a\,d\nu/V(w,f)$ 为律，$\nu$ 为裸前缀测度。起窗 $w$ 可只含一个真点。这里正格点权 $f_i$ 已换算到 $Y$ 单位。

分别用两种先验给出横向报告 $dO_t=Y_D^\perp\,dt+dB_t$，$0\le t\le T$，$T<\infty$ 任意固定。

* 记 $\mathbb Q$ 为[末图试验](prefix.md#试验和结论)，给定 $\omega$ 后先完成桥再在末图抽自旋，不给出后段和终点。此时信号带末图半径。
* 记 $\mathbb P$ 为在 $q$ 图直接抽自旋，$D$ 上尚未扣量。两种试验取同一前缀边缘。

在任一份历史上，用 $\mathbb P$ 的先验更新，令
$$
   G_{ij}(t)=\langle Y_i^e Y_j^e\rangle_{q,t},\quad
   k_i(t)=\langle X^eY_i^e\rangle_{q,t},\quad
   a_t=\sum_i f_i k_i(t),\quad p_i(t)=k_i(t)/a_t .
$$
由[固定一枚真实终端 (2)](prefix.md#一枚真终端和一根不报告的轴)，有
$$
       \frac{d\mathbb Q}{d\mathbb P}\Big|_{\omega,O_{[0,t]}}
                   =a_t/a,\qquad
       \Pr_{\mathbb Q}(j=i\mid\omega,O_{[0,t]})= f_i p_i(t).        \tag{1}
$$
特别每个 $p_i$ 都是 $\mathbb Q$ 下的非负鞅。

## 结论

以 $\|\cdot\|$ 表向量二范数，$\|\cdot\|_{\rm F}$ 表矩阵二范数。在 $\mathbb Q$ 和 $\mathbb P$ 两种概率下，
$$
  \boxed{\begin{aligned}
       &\sup_{0\le t\le T}\|p(t)-p(0)\|\longrightarrow0 ,\\
       &\|p(0)\|+\sup_{0\le t\le T}
            \left(\|G(t)\|_{\rm F}+|\log(a_t/a)|\right)
                                  \quad\text{紧}.
  \end{aligned}}                                                     \tag{2}
$$
第一行的平方即终点概率相对格体积测度 $1/n$ 的密度差的二次积分。没有只用总变差换取这条平方结论。定义当前图在各点横向实源的梯度 $\nabla$，求导时固定单点二次项。还得到
$$
       \int_0^T\sum_{i\in D}\|\nabla p_i(t)\|^2\,dt
                           \longrightarrow0
                              \qquad\text{依 }\mathbb Q\text{ 概率}.  \tag{3}
$$
各结论在不报告 $e$ 的逐点可预测矩阵 $A_t$、$\|A_t\|\le1$ 时也成立，只须 (3) 中梯度乘 $A_t$，并以 $dO_t=A_tY_D\,dt+dB_t$ 的相应后验作定义。

## 两条有限图估计

当前图有实场及负半定单点二次作用，$e$ 为空轴。令 $A$ 为给同一历史后按 $\mathbb Q$ 计算的 $Y_D^e(Y_D^e)^{\mathsf T}$ 的条件均值，使用末图读数。令 $r=G f$，暂略时间下标。则
$$
       f^{\mathsf T}G f\le C f^{\mathsf T}A f,\qquad
        0\le G_{ij}\le C\big(A_{ij}+p_i r_j+p_j r_i\big) .            \tag{4}
$$
确实按空轴读完 $X\to f$ 后，余图保留同一横向实源及负平方势，均乘实际半径。故当前图中指定按 $X f\mid i j$ 配对的四腿质量是 $a_t A_{ij}$，这正是[空轴指定路径](../reconnect/emptyaxis.md#指定接法的二次型)。这里 $X$ 也用作非负窗标签。第一式只需空轴上两个实源。令 $u=t'^2/2$，
$$
 P(u)=\langle e^{t'Y^e(f)}\rangle_{q,t},\qquad
 Q(u)=\frac{\langle X^e e^{t'Y^e(f)}\rangle_{q,t}}{t' a_t}.
$$
空轴实源有[实根及留数非负](../../continuity/last-axis.md#实根处的权重)。如[单腿交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)，
$Q'(0)\ge P'(0)-\lambda_1$，$\lambda_1$ 是 $P$ 最大根参数。具体地，在有限稳定逼近中关于空轴的特征函数实根，沿 $X$ 的对数导数在正实根处的留数非负。合并正负根、还原实磁源后，$Q/P$ 是 $1/(1+\lambda u)$ 的概率平均，$\lambda$ 取相应的根参数或零。对非正权点先在 $f$ 中补小正权再取限。故差至多
$$
       \lambda_1\le\sqrt{P'(0)^2-P''(0)}
                           \le\sqrt{2/3}\,P'(0).
$$
末步只用实际四次矩不小于二次矩平方。对四枚同轴标签按 $X$ 接到哪一枚 $f$ 展开，$Q'(0)=f^{\mathsf T} A f$，$P'(0)=f^{\mathsf T}G f$，得第一式。

对第二式，按[两条指定桥的极化 (1)](../schur/gram.md#两条指定桥)，将
$a_t(G_{ij}-A_{ij})$ 写成
$$
                   D_{Xi}(f,j)+D_{fi}(X,j)-D_{Xf}(i,j) .
$$
每一 $D$ 在括号内半正定，正窗的对角至多为相应两份二点之积。用 Cauchy 再除以 $a_t$ 得
$$
           |G_{ij}-A_{ij}|\le
            \sqrt{r_i p_j G_{ij}}+
            \sqrt{r_j p_i G_{ij}}+\sqrt{p_i r_i p_j r_j} .
$$
吸收两项中的 $G_{ij}$ 即证 (4)。

若 $\|A\|_{\rm F}+\|p\|\le M$，则有
$$
 \begin{aligned}
       \|G\|_{\rm F}+\|r\|&\le C_M,\\
       \|\mathbf1_S G p\|^2&\le C_M
                \left(\|\mathbf1_S p\|^2+\|\mathbf1_S A\|_{\rm F}\right)
                         \qquad(S\subset D) .                       \tag{5}
 \end{aligned}
$$
确实 $\|r\|^2\le\|G\|_{\rm F} G(f,f)$，代回 (4) 即得第一行。第二行将 $\mathbf1_S$ 视作坐标投影，先用
$$
       \|\mathbf1_S r\|^2
       \le G(f,f)\|\mathbf1_S G\mathbf1_S\|_{\rm F}
       \le C_M\big(\|\mathbf1_S A\|_{\rm F}
                       +\|\mathbf1_S p\|\,\|\mathbf1_S r\|\big).
$$
然后将 (4) 与 $p\ge0$ 相乘，应用这份估计即得。

## 先验列和末图的控制

取与[末图磁核](prefix.md#前缀可见的磁核)相同的胞投影 $P_m,Q_m$。有
$$
          \mathbb E\|p(0)\|\le C,\qquad
        \lim_{m\to\infty}\limsup_R\mathbb E\|Q_m p(0)\|=0.           \tag{6}
$$
对第二式按 (1) 的前缀边缘消去分母，只需估计 $\int\|Q_m k\|\,d\nu$。对固定真面作[向量值反射](../continuation/predict/mirror.md#向量值的首达端)，对偶向量可读 $\omega$。前缀平方只留两枚活动端，至多为 $V(w,\theta w)\lesssim1$，另一平方为 $\mathbb E\langle Y_D^e,Q_m\theta Y_D^e\rangle$，由跨面核一致连续趋零。第一式用恒等投影即可。

$A_t$ 是 $\mathbb Q$ 下的矩阵鞅。末图报告的高斯比较中空轴未动，故[全色报告的后验矩](prefix.md#从二阶到整个报告)及 Doob 给
$$
      \mathbb E_{\mathbb Q}\sup_{t\le T}\|A_t-K\|_{\rm F}^2=o(1),
       \qquad
      \mathbb E_{\mathbb Q}\sum_i f_i|p_i(T)-p_i(0)|=o(1) .          \tag{7}
$$
这里 $K$ 为初图相应单轴磁核。第二式由[终点和报告的联合比较 (1)](prefix.md#试验和结论)再用一次三角不等式，因高斯比较中给定 $\omega$ 后，终点和报告独立。由次鞅极大值界，第二式中绝对值和的全程上确界依概率趋零。

## 升到列的二次积分

在 $\mathbb Q$ 下，$p_i$ 是两份报告似然之比乘初值，故创新系数正是横向场梯度。后验中 $G,k_i,r_i$ 都按实际半径计。由[空轴三角 (1)](../schur/triangle.md#梯度与缺额)，
$$
       \frac{d[p_i]_t}{dt}=\|\nabla p_i\|^2
               \le4p_i(G p)_i +4p_i^2\langle p,r\rangle ,
       \qquad
            \|\nabla\log a_t\|^2\le2\langle p,r\rangle .             \tag{8}
$$
事实上对 $k_i$ 用 $|\nabla_j k_i|^2\le2 G_{ij} k_i k_j$，对 $a_t$ 用
$|\nabla_j a_t|^2\le2r_j a_t k_j$。按商微分即得，$j$ 处梯度取全部横向颜色。自适应矩阵时等号右边改成 $\|A_t^{\rm obs}\nabla p_i\|^2$，两个上界不变，$A_t^{\rm obs}$ 指观测矩阵。

固定很大的 $M$，在初值 $\|p(0)\|\le M$ 的事件 $E_M$ 上工作。首遇 $\|p\|\ge M+1$ 或 $\|A_t\|_{\rm F}\ge 1+\sup_R\|K\|_{\rm F}$ 时停止，至多读到 $T$，记此时为 $\sigma$。若后一个条件在起点就成立，取 $\sigma=0$。写
$$
       F_b(t)=\sum_i\left(p_i(t\wedge\sigma)-b/\sqrt n\right)_+^2 .
$$
因 (6)，有
$$
       \lim_{b\to\infty}\limsup_R\mathbb E[\mathbf1_{E_M} F_b(0)]=0.
$$
确实先投到固定胞，胞常数列在 $E_M$ 上逐点受 $C_m M/\sqrt n$ 控制，余项平方的均值至多 $M\mathbb E\|Q_m p(0)\|$。

在停止前取 $S=\{i:p_i>2b/\sqrt n\}$，$|S|/n\le C_M/b^2$，$\|\mathbf1_S p\|^2\le4F_b$。核 $K$ 每行二范数至多 $C/\sqrt n$，因而 $\|\mathbf1_S A_t\|_{\rm F}\le C_M/b+\|A_t-K\|_{\rm F}$。由 (5)、(8) 得
$$
     \sum_{i\in S} d[p_i]_t/dt
              \le C_M ( F_b +1/b+\|A_t-K\|_{\rm F}) .
$$
对 $F_{2b}$ 用 Itô，结合 (7)，令 $u_b(t)=\mathbb E_{\mathbb Q}[\mathbf1_{E_M}F_b(t)]$，则
$$
          u_{2b}(t)\le u_{2b}(0)+C_M\int_0^t u_b(s)\,ds
                                    +C_{M,T}/b+o(1) .
$$
可先平滑平方正部。先取 $R$ 上极限，再送 $b\to\infty$，因 $u_b$ 有界且关于 $b$ 递减，所得函数由 Gronwall 恒为零。特别是对终时用 (7) 就有
$$
       \mathbb E_{\mathbb Q}\mathbf1_{E_M}
                        \|p(\sigma)-p(0)\|^2=o(1).
$$
具体地，先截到 $b/\sqrt n$，列差的截断平方和至多 $b$ 乘 (7) 中的绝对值和，后者到停时只会减小期望。其余用 $F_b(T)$ 和 $F_b(0)$。由 Doob 和鞅等距，同样有
$$
     \mathbb E_{\mathbb Q}\mathbf1_{E_M}
       \left(\sup_{t\le\sigma}\|p(t)-p(0)\|^2
                          +\sum_i[p_i]_\sigma\right)=o(1).          \tag{9}
$$
由 (7)、(9)，在 $E_M$ 内到 $T$ 以前触发停止的概率趋零。

## 两种历史概率

给定 $\omega$，$a_t/a$ 是 $\mathbb P$ 下的密度鞅，创新系数除以自身就是 $\nabla\log a_t$。在 $\mathbb Q$ 下其逆有相反的对数扩散系数。由 (5)、(8)，在 $E_M$ 内直到 $\sigma$，对数的二次变差率至多 $C_M$，两种律下漂移率的绝对值也至多 $C_M$。因此
$$
   \sup_R\ \mathbb E_{\mathbb Q}\bigg[
       \mathbf1_{E_M}\exp\Big(l\sup_{t\le\sigma}|\log(a_t/a)|\Big)\bigg]
                        \le C_{l,M,T}\qquad(l<\infty)
$$
按指数鞅即得。特别由 (1)，$E_M$ 内停止触发及 (9) 的概率比较都传到 $\mathbb P$。先固定 $M$ 再放开，由 (6) 及 (5) 完成 (2)、(3)。同一证明表明两份历史概率互相一致绝对连续，即任一律的概率趋零都推出另一律也趋零。没有由此断言 $a_t/a$ 趋于一。

最后若在 $\mathbb Q$ 中一并给出实际终点 $j$，对历史事件未取条件时 (2)、(3) 不变。对终点可读的检验，(7) 的绝对值和还可用 (2) 的平方密度结论在 $\ell^2$ 测试下使用。例如可按历史选一列 $v$，$\sum_i v_i^2/n\le1$。则更新终点律与初始终点律对 $v$ 的积分之差以上确界计依概率趋零。这仍是对末图报告及前缀合计的结论。
