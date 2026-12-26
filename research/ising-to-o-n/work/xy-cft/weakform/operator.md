# 由弱交换子的对角上界取得自伴核心

**函数分析引理，研究推导待复核。** 采用[正半径的闭二次算子笔](../modular/pencil.md)的记号。这里不需要磁场。$C$ 为 Hilbert 空间 $\mathcal V$ 上非负自伴算子，也表示它的闭形式。$\mathcal D=\operatorname{Dom}C^{1/2}$，内积第二槽线性。$B$ 是 $\mathcal D$ 上对称形式，令 $b=B/2$，有
$$
              |b[w]|\le\|w\|\sqrt{C[w]} .
$$
把 $L=1+C$ 的有界谱带并记为 $\mathcal E$。定义
$$
       F(v,w)=i\big(b(v,Cw)-b(Cv,w)\big)\qquad(v,w\in\mathcal E).
$$
在这里 $b$ 只在两槽作形式，不要求 $\mathcal D$ 上有表示它的算子。

## 两个结论

若对某个 $K<\infty$ 有
$$
           |F[w]|\le K\langle w,Lw\rangle
                          \qquad(w\in\mathcal E),                   \tag{1}
$$
则 $b$ 在 $\mathcal D$ 上有算子表示，
$$
  b(v,w)=\langle v,bw\rangle,\qquad
  \|bw\|\le K'\|L^{1/2}w\|\qquad(v,w\in\mathcal D).
$$
此算子本质自伴，$\mathcal E$ 是算子核心。因此有[正半径漂移所需的核心 (1)](../modulus/sum.md#附加的算子条件)，不需另设自伴扩张。仍以 $b$ 表闭包，$Z_t=e^{-itb}$ 保持 $\mathcal D$。

若更有
$$
 \boxed{\qquad
    |F[w]|\le\epsilon C[w]+K_\epsilon\|w\|^2
             \quad(w\in\mathcal E,\ \epsilon>0)
       \qquad}                                                      \tag{2}
$$
且每个 $K_\epsilon<\infty$，则对各个固定 $t$ 有
$$
       C[Z_t w]-C[w]\le\epsilon C[w]+K_{\epsilon,t}\|w\|^2
                            \qquad (w\in\mathcal D,\ \epsilon>0).    \tag{3}
$$
这里只用一个形式 $C$ 的相对界，未要求对 $\tau^2+2\tau b+C$ 的各个相对界一致。此差在[两份远隔的楔算子](mass.md)上足供取极限。未从磁网或闭形式的一般性质证明 (1)、(2)。

## 相隔的两条谱带

写 $P_n=\mathbf1_{[2^n,2^{n+1})}(L)$，$n=0,1,\ldots$。记 $b_{mn}, F_{mn}$ 为第 $n$ 带到第 $m$ 带的矩阵块。有限个谱带的和上两形式均有界，由对角上界极化可知。对 $|m-n|\le1$ 用 $b$ 自身的对角界即有 $\|b_{mn}\|\lesssim 2^{n/2}$。

对 $m\ge n+2$，令 $L_j=L|_{P_j\mathcal V}$。由定义
$$
        L_m b_{mn}-b_{mn}L_n=iF_{mn},\qquad
                \|F_{mn}\|\le 2K\,2^{(m+n)/2}.
$$
第二式是 (1) 在 $L^{1/2}$ 范数中的极化。将第一式在左、右分别乘 $e^{-rL_m},e^{rL_n}$，从 $r=0$ 积至无穷，得
$$
          \|b_{mn}\|\le
        \frac{2K\,2^{(m+n)/2}}{2^m-2^{n+1}}
                  \le 4K\,2^{-(m-n)/2}.
$$
另一侧由取伴随。于是远带的和由可和卷积核给出 $\mathcal V$ 上有界算子，近带的和由有限条对角线给出 $\mathcal D$ 到 $\mathcal V$ 的有界算子。两者合起在 $\mathcal E$ 上表示 $b$。按原形式的图连续性，表示延至 $\mathcal D$。

## 没有亏格

将这个对称算子先定义在 $\mathcal D$。$\mathcal E$ 是其图稠密子空间，且 (1) 对 $w\in\operatorname{Dom}C$ 成立，因 $(Cw,bw)$ 可同时按 Hilbert 范数逼近。若 $b^*z=\pm i z$，取 $w=(1+sC)^{-1}z$，$s>0$，则
$$
 \begin{aligned}
       2\langle z,(1+sC)^{-1}z\rangle
         &=|\langle z,bw\rangle-\langle bw,z\rangle|\\
         &=s|\langle Cw,bw\rangle-\langle bw,Cw\rangle|
          \le sK\|L^{1/2}(1+sC)^{-1}z\|^2 .
 \end{aligned}
$$
右端趋零，由 $s(1+c)/(1+sc)^2$ 的有界性和逐点极限可知。因此 $z=0$，两个亏格均为零。

## 先截断再搬运

取 $P=\mathbf1_{[1,n]}(L)$，$b_n=P b P$ 为全空间有界自伴算子。对 $w\in\mathcal D$，令 $w_n(t)=e^{-it b_n}P w$。$C[w_n(t)]$ 对 $t$ 的导数恰为 $F[w_n(t)]$。两个槽中的 $P$ 可由 $C P=P C$ 消去。(1) 给
$$
             \|L^{1/2}w_n(t)\|^2
                         \le e^{K|t|}\|L^{1/2}w\|^2 .
$$
由 $b_n$ 在算子核心 $\mathcal E$ 上趋于 $b$，有 $w_n(t)\to Z_t w$。确实在 $(b\pm i)\mathcal E$ 上先用预解式界得到强预解式收敛，再取连续函数演算，酉群可由谱律紧性撤去尾部。由闭形式的下半连续性得同一图上界，改用 $-t$ 给域的双向保持。

在 (2) 下，任取 $\eta>0$，同法得到
$$
           C[Z_t w]\le e^{\eta |t|}C[w]
                        + |t|e^{\eta|t|} K_\eta\|w\|^2 .
$$
按 $t,\epsilon$ 取 $\eta$ 充分小即得 (3)。
