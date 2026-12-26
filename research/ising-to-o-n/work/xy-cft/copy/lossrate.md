# 小半径对数凸性只用分数次热步损耗

**条件定理，研究推导待复核。** 取[固定一段热流](convex.md)的 W、$g=e^{-H}\gamma$、$K=H+Q$、$E,V,d$，取[增长权热步](../weakform/outward.md)
$$
      F_b(s)=e^{e^{-s}Q/b}e^{-b(e^s-1)H}e^{-Q/b},\qquad
      \Delta_b(s)=\|g\|^2-\|F_b(s)g\|^2
                   \qquad(b>0,\ s\ge0).
$$
本页的 $\Delta_b$ 是非负损耗，区别于磁标度维数 $\Delta$。设
$$
     M(x)=\|e^{-e^{2x}Q}g\|,\qquad N(x)=e^{dx}M(x),\qquad x\ge0 .
$$

## 结论

若某个 $T>0$ 和某个 $\theta>d$ 满足
$$
                    \Delta_b(T)=O(b^\theta)
                                      \qquad(b\downarrow0),         \tag{1}
$$
则存在极限
$$
                   q=\lim_{x\to\infty}-x^{-1}\log M(x)
                                \in[0,d].                           \tag{2}
$$
若 $q=d$ 则全阶磁共形。另在已知 $\sup N(x)<\infty$ 时，(1) 只需 $\Delta_b(T)=o(b^d)$ 就有共形。不假设 $D_T[g]<\infty$、角算子域或压强。

## 沿流动高斯的局部范数

由[正向终点的耗散恒等式](../weakform/outward.md#流动截断的配对)，对
$Y(s)=F_1(s)f$，$f$ 为原空间向量，$0\le t\le T$，有
$$
 \partial_s Y=iLY-e^s H Y,\qquad
   2\int_0^t e^s H[Y(s)]\,ds=\|f\|^2-\|Y(t)\|^2 .
$$
弱导数先取有界支撑测试。固定 $0\le t\le T$，记
$$
    D(s)=\exp(-2 e^{2(t-s)} Q),\qquad
    m(s)=\|\sqrt{D(s)}Y(s)\|\qquad(0\le s\le t).
$$
按该处流动配对，
$$
          \partial_s m(s)^2=-2e^s\Re H(Y(s),D(s)Y(s)).
$$
高斯可先乘流动的远端截断，在零附近导数为零，混合交换式如[高斯乘子图界](../modulus/one.md#在此子空间上闭合能量)含零端成立，随后按 $L^2(E)$ 放开远端。

对 $v\in E$，有
$$
               \sqrt{H[Dv]}\le C_T\big(\sqrt{H[v]}+\|\sqrt D v\|\big).
$$
确实用[切开式](harmonic.md#半径截断的基本式)
$$
     H[Dv]\le\sqrt{H[v]H[D^2v]}+\tfrac14\|(\partial_R D)v\|^2 ,
$$
其中 $\sqrt{H[D^2v]}\le C_T(\sqrt{H[Dv]}+\|Dv\|)$，
$|\partial_R D|\le C_T\sqrt D$，吸收即得。记
$\epsilon=(\int_0^T e^s H[Y(s)]\,ds)^{1/2}$，积分及 Cauchy 给
$$
    |m(s)^2-m(0)^2|
      \le C_T\big(\epsilon^2+\epsilon\sup_{0\le r\le t}m(r)\big).
$$
先得 $\sup m\le m(0)+C_T'\epsilon$，再按 $m(0)\le\epsilon$ 与其余情况分开，即有
$$
   \big|\|e^{-Q}Y(t)\|-\|e^{-e^{2t}Q}f\|\big|\le C_T''\epsilon .     \tag{3}
$$

## 同一振子热方程

取 $b=e^{-2x}$，$f=f_x=e^{dx} S_x g$，$w_x=e^{-Q}f_x$，则
$$
       Y(s)=e^{dx} S_x F_b(s)g,\qquad
       \epsilon^2=\tfrac12 e^{2dx}\Delta_{e^{-2x}}(T).
$$
上式用 $S_x^*F_1(s)S_x=F_{e^{-2x}}(s)$。令
$W(s)=e^{ds}e^{-Q}Y(s)$，由[相位延拓与热方程 (4)](convex.md#指数小的热方程误差)
$$
      \partial_s W=(d-K)W+\mathcal E(s),\qquad
      \mathcal E(s)(v)=e^{ds}(1-e^s)H(e^{-Q}v,Y(s)).
$$
这里 $Y\in L^2(E)$，即使没有半径矩也可用该配对。先取有界半径的 $v\in E$，由局域性在 $Y$ 的支撑相关部分截断。所得等式各项在 $V^*$ 中有界，且 $W\in L^2(V)$，故撤去对 $v$ 的截断。于是
$\|\mathcal E\|_{L^2(V^*)}\le C_T\epsilon$，连同 (3) 及同一热方程误差估计，得到
$$
       \big|N(x+s)-\|e^{(d-K)s}w_x\|\big|
                         \le C_T e^{dx}\sqrt{\Delta_{e^{-2x}}(T)}
                                 \qquad(0\le s\le T).               \tag{4}
$$

在 (1) 下，(4) 右端按 $e^{-(\theta-d)x}$ 衰减。[一列次指数增长的论证](convex.md#一列次指数增长就给一致有界)给 $p(x)=\log\max(1,N(x))$ 加上一项 $A e^{-(\theta-d)x}$ 后沿步长 $T/2$ 的各格列凸。故 $p(x)/x$ 沿一条格列有极限，由 $0\le p(x)\le dx+O(1)$ 知在 $[0,d]$。因 $M(x)$ 不增，夹在相邻格点之间即得全轴同一极限。由[一次半径谱序](../atlas/causal.md)
$$
       M(x)\ge \|g\|(1+e^{2x})^{-d/2},
$$
故可把 $p$ 中截断的一去掉，得到 (2)。

当 $q=d$ 时，由凸性仍得 $\sup N<\infty$。[物理伸缩的平均](convex.md#物理伸缩的平均产生临界本征向量)及该页最后的磁迹识别便给共形。具体用该页 (7)，其右端的指数误差现在由 (4) 控制。若已知 $\sup N<\infty$，则误差只须 $o(1)$，因积分后除以区间长度已趋零，仍有 $(1-P^2)\psi=0$。这就给最后所说的 $o(b^d)$ 版本。
