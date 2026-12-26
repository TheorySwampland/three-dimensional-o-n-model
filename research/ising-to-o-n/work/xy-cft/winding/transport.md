# 连续传递预测表后的终图平方误差

**研究推导，待复核。** 取[跨割桥删除](edge.md)的有限零场 XY，$D,S$ 之间的边强为 $2t B$。反向时钟记为 $u=1-t$，过程的当前全图核记为 $F(u)=F_{1-u}^{q(1-u)}$，$F(0)=G$。两侧初始的自由核仍为 $A,C$。任取实表 $w,h$，分别支于 $D,S$。

## 传递方程

在反向过程上连续改变 $S$ 的系数，$D$ 端系数保持固定。令
$$
  \frac d{du} f_S(u)=B^{\mathsf T}(F(u) f(u))_D,\qquad
             f_D(u)=w,\qquad f_S(0)=-h .
$$
每次删桥时 $f$ 不跳。有限图上有界矩阵的线性方程给出唯一连续解，它只使用已读资料。写
$$
    f_S(u)=z(u)-Y(u)h,\qquad z(0)=0,\quad Y(0)=I .
$$
令 $C_{\rm end}$ 为 $u=1$ 的断开图在 $S$ 内的实际二点。则
$$
 \boxed{\begin{aligned}
  M_S(w,w)-G(w-h,w-h)
    ={}&2\int_0^1 \mathbb E\sum_{i\in D,s\in S} B_{is}
                          L_{is}^{q(1-u)}(f(u))\,du\\
      &-\mathbb E\|z(1)-Y(1)h\|_{C_{\rm end}}^2 .
 \end{aligned}}                                                      \tag{1}
$$
$\|v\|_K^2=v^{\mathsf T}Kv$。这里 $M_S$ 保留原图真空，$L_{is}^q$ 取当前 $t$ 的割边强。式 (1) 只在过程末端支付一个平方，沿途的积分为非负。止于任意固定时刻也有
$$
       \frac d{du}\mathbb E\,F(u)(f(u),f(u))
           =2\mathbb E\sum_{is} B_{is} L_{is}^{q(1-u)}(f(u))
                                                     \quad\text{几乎处处}.
$$
事实上由[跨割边微分](edge.md#恒等式)，写 $m=F(u)f(u)$，则固定 $f$ 时反向漂移为
$$
      2\sum_{is} B_{is}\,[L_{is}^{q}(f)-m_i m_s] .
$$
改变 $f_S$ 的一阶项恰为 $2m_S^{\mathsf T}B^{\mathsf T}m_D$，故得微分式。$u=1$ 时两侧断开，终图在 $D$ 侧的平均核恰为 $M_S$，从而得到 (1)。

## 逐实现的比较

以下 $w\ge0$。置 $p=B^{\mathsf T}A w$。逐实现有
$$
 \boxed{\qquad
           0\le z(u),\qquad  I\le Y(u),\qquad
                       z(u)\le Y(u)p-(1-u)p .
       \qquad}                                                     \tag{2}
$$
矩阵序在本节均为逐项。前两式由 $z,Y$ 的方程系数非负。证明第三式时取 $h=p$，记 $r=f_S+t p$。由从 $D$ 端第一次跨割的 [Simon–Lieb 估计](../../large-charge/schursimon.md#结论)，有
$$
              (F w)_D\le A w+t F_{DS} B^{\mathsf T}A w
                            =A w+t F_{DS} p.
$$
具体地，先按当前减弱半径的图应用估计，把未越割部分和首段都用恢复到一的 $D$ 自由核放大。于是
$$
     r(0)=0,\qquad r'\le B^{\mathsf T}F_{DS}r .
$$
由线性比较给 $r\le0$，得 (2)。同样从 $D$ 端第一次跨割再接到 $S$ 的任一点，得 $(Fw)_S\le tF_{SS}p$，故对这份 $f$ 始终有 $(F f)_S\le0$。

## 小算子范数时的确定上界

取 $K=B^{\mathsf T}A B C$，假设 $\rho=\|A^{1/2} B C^{1/2}\|_{\rm op}<1$。则逐项
$$
  \begin{aligned}
     Y(u)&\le Y_0(u):=(I-t^2 K)^{1/2}(I-K)^{-1/2},\\
     z(u)&\le (Y_0(u)-tI)p .
  \end{aligned}                                                     \tag{3}
$$
这里用沿幂级数定义的主平方根。确实按[两侧的迭代](weak.md#使用同一向量的接合下界)，
$$
   B^{\mathsf T} F_{DS}\le t K (I-t^2K)^{-1},\qquad
   B^{\mathsf T} F_{DD}w\le (I-t^2 K)^{-1} p.
$$
上界在对应正系数线性方程中给出 $Y_0$ 和 $(Y_0-tI)p$，可直接对 $u$ 微分验证。因此 $d=p^{\mathsf T}C p$ 满足
$$
 \begin{aligned}
  \mathbb E\|Y(1)p\|_{C_{\rm end}}^2
      &\le p^{\mathsf T}C(I-K)^{-1}p\le\frac d{1-\rho^2},\\
  \mathbb E\|Y(1)p-z(1)\|_{C_{\rm end}}^2
      &\le \mathbb E\langle Y(1)p-z(1),Y(1)p\rangle_{C_{\rm end}}
        \le\frac d{1-\rho^2}-G(w,p).
 \end{aligned}                                                       \tag{4}
$$
第一行用 $C_{\rm end}\le C$ 逐项及 $K$ 关于 $C$ 的自伴性。第二行第一步由 (2) 及 $C_{\rm end}$ 逐项非负。最后一步把 (1) 极化于初始表 $w$ 和 $p$。两份传递表均非负，[四点核逐项正性](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)使极化后的积分非负，所以终图内积 $\mathbb E\langle z(1),Y(1)p\rangle_{C_{\rm end}}\ge G(w,p)$。后者由[接合下界](weak.md#使用同一向量的接合下界)至少为 $(1-\rho^2/(1-\rho^2)^2)d$。于是末端平方只付 $O(\rho^2 d)$，例如 $\rho\le1/2$ 时。

对强割，(1) 与 (2) 仍然精确。要证明任意图的实际避开比较，只需找一个确定初值 $h$ 使负项不超过正项。用 $h=p$ 时 (2) 固定了误差符号，尚未给出一般情形的大小比较。
