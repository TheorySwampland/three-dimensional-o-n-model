# 全部分量数的多条路径联合布朗极限

三维最近邻单位球面铁磁，固定任意有限 $N\ge2$ 的有序点。用[两尾记录](branch.md#两种路径)的图、缩放和拓扑。记
$$
    \alpha=\frac{m}{2d},\qquad D=\frac{\rho}{2d},\qquad
    d=3\beta\,\nu(X_0X_{\mathbf e_1}-Y_0Y_{\mathbf e_1})>0 .
$$
$m$ 是磁化长度，$\nu$ 选向 $X$，$Y$ 为任一横轴，$\rho$ 是刚度。以下为研究证明，待复核。

## 定理

在两种极限下，微观图的极限为 $G\sim\Pi_s$。给定 $G$，在所有双向无限路径的所有尾上，彼此独立放置从零出发、生成元 $D\Delta$ 的三维布朗运动 $B$。每条尾的极限记录是
$$
 \boxed{\qquad
   \begin{cases}
        (\infty,B), &\text{严格零场},\\
        (T,B_{\cdot\wedge T}), &\text{弱场},\quad
            T\sim\operatorname{Exp}(\alpha)\ \text{独立于 }B .
   \end{cases}\qquad}                                                \tag{1}
$$
弱场的各个停止时刻也彼此独立。仍沿同一条微观路径走有限步时，同一尾只取一次记录。特别，弱场从一枚场腿按[原取样法](occupation.md#定理)出发的整条开链，连同时长也有 (1) 第二行的连续路径极限。

[严格零场的连续模](maximum.md#定理)及[正场的连续模](tight.md#结论)给所有 $N\ge2$ 的紧性。此前用[两根横轴](path.md#定理)识别过 $N\ge3$ 的单条路径。这里仅从全体 $N\ge2$ 的单时刻端点出发，靠平稳标记和同点换配确定行进次序，并且同时识别任意多条不同路径。结论是图和记录的联合弱收敛，不是对每一张固定微观图抽取确定轨迹时的逐样本弱收敛。

## 严格零场

由[同点换配 (3)](branch.md#从对到尾)，任一子列极限中，各尾给定一个共同的随机概率测度 $Q$ 后独立，$Q$ 与 $G$ 独立。按原点无限配对有向取根时仍成立，因为取根只按 $G$ 乘权，且点度一致可积。写 $W(t)$ 为以根为零点、向两侧延伸的极限路径。移根保持有向取根律，故 $W$ 有平稳增量。具体地，移 $\lfloor R^2 a\rfloor$ 步即在极限中把 $W$ 换成 $W(a+\cdot)-W(a)$，用紧性即可。

任取 $t>0,\ p\in\mathbb R^3$，令 $\lambda=D|p|^2$，
$$
                 Z_Q(t,p)=\int e^{\mathrm i p\cdot W(t)}\,dQ .
$$
由[每一固定区间的端点](maximum.md#定理)，
$$
     \mathbb E Z_Q(t,p)=e^{-\lambda t},\qquad
     \mathbb E |Z_Q(t,p)|^2
       =\mathbb E e^{\mathrm i p\cdot(W(t)-W(-t))}
       =e^{-2\lambda t}.
$$
故 $Z_Q(t,p)=e^{-\lambda t}$ 几乎必然。利用可数稠密集和连续性可以对所有 $t,p$ 同时使用。

因为给定 $Q$ 后两尾独立，正侧任意单时刻的特征函数在给定整条负侧后仍为上面的常数。由平稳增量，每个区间增量都独立于左端以前全部增量，且有规定的高斯律。因此 $W$ 是双向布朗运动。其两尾无条件也独立，故对 $\mathcal C$ 上任意有界连续实测试 $f$，
$$
                   \mathbb E (Qf)^2=(\mathbb E Qf)^2 .
$$
对可数决定族取交，$Q$ 几乎必然是同一份布朗律。这同时消去了不同路径之间的混合。

## 弱场先固定两尾的时长

任取联合收敛子列。仍记 $Q$ 为单尾的随机条件律。用[访问取根式 (2)](branch.md#先得到每条路径一对记录)中从场腿出发的极限 $(T,X)$。根的左右时长 $a,b$ 的无条件联合密度为
$$
                    \alpha^2 e^{-\alpha(a+b)}\,da\,db .
$$
故由条件独立，对单尾时长的任一有理区间，其 $Q$ 概率方差为零。于是 $Q$ 的时长边缘几乎必然为固定的 $\kappa(dt)=\alpha e^{-\alpha t}dt$。

对 Borel 集 $A\subset\mathbb R_+$ 令
$$
    Z_Q(A,p)=\int\mathbf1_{\{t\in A\}}e^{\mathrm i p\cdot W(t)}
                                              \,Q(dt,dW),\qquad
    g(A,p)=\int_A e^{-\lambda t}\,\kappa(dt).
$$
按有向访问取根，两个尾端点之差就是整条开链的位移。由[整链端点式 (1)](branch.md#先得到每条路径一对记录)，在给定 $a,b$ 后该位移的特征函数为 $e^{-\lambda(a+b)}$。因而
$$
         \mathbb E\left[\overline{Z_Q(A,p)}Z_Q(B,p)\right]
                               =g(A,p)g(B,p).                       \tag{2}
$$
这里整链按 $T$ 乘权，给定 $T$ 后选切点是独立均匀的，故给定 $a,b$ 没有进一步偏置整链。

为去掉 (2) 可能留下的共同相位，取 $A=[0,\delta]$。由 Jensen，
$$
 \mathbb E\left|\frac{Z_Q(A,p)}{\kappa(A)}-1\right|^2
 \le \frac{\alpha}{\kappa(A)}
          \mathbb E\int_0^{T\wedge\delta}
                    |e^{-\mathrm i p\cdot X(a)}-1|^2\,da
                       \longrightarrow0 .
$$
右侧用 (2) 所据的访问取根律及 $X(0)=0$、路径连续性。故 $\mathbb E Z_Q(B,p)=g(B,p)$，再由 (2) 的对角值得
$$
                 Z_Q(B,p)=g(B,p)\qquad\text{几乎必然}.              \tag{3}
$$
按可数区间和有理频率取交，(3) 说明给定 $Q$ 后单尾时长与终点的联合律已固定。因此该尾的时长与终点一起独立于反侧的整条轨迹。

## 从后段位移恢复场腿出发行进次序

令 $\mathbb E_T$ 为原场腿极限给定时长后的期望。由上一节，按配对取根时，给定 $a,b$ 和全部前段后，后段位移有时长 $b$ 的布朗增量律。由于反侧轨迹 $U_a$ 能恢复整条前段（末端为 $-X(a)$），对几乎每个 $T$ 和几乎每个 $0<a<T$，
$$
    \mathbb E_T\!\left[F(X_{\cdot\wedge a})
               e^{\mathrm i p\cdot(X(T)-X(a))}\right]
       = e^{-\lambda(T-a)}\mathbb E_T F(X_{\cdot\wedge a}).          \tag{4}
$$
从可数决定族的有界连续测试及有理频率开始，由路径连续性将切点延至每个 $a$，再扩成全部有界可测测试和频率。这里给定 $T$ 后，按访问取根所作的时长乘权已经抵消。

对 $0\le a<b\le T$，将 (4) 左端的指数按 $b$ 拆开。再用切点 $b$ 的 (4) 积掉最后一段，除以非零的 $e^{-\lambda(T-b)}$ 即有
$$
    \mathbb E_T\!\left[F(X_{\cdot\wedge a})
               e^{\mathrm i p\cdot(X(b)-X(a))}\right]
       = e^{-\lambda(b-a)}\mathbb E_T F(X_{\cdot\wedge a}).
$$
因此条件于 $T$ 的整链是布朗运动停在 $T$。这直接给场腿出发的结论。回到访问取根式，独立指数的两段时长配上独立的反向和正向布朗增量，故两尾无条件独立。与严格零场同样，所有 $Qf$ 的方差为零，得到 (1)。所有子列极限相同，证毕。
