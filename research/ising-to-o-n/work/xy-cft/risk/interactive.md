# 给定任意两端交错观测后的单个协方差

**格点推导，待复核。** 用[中间真表](relay.md)的假设、$t=\rho^\gamma$ 和 $e_t=t^4\log^2(2/t)$。图可任意删弱。两张真角表 $U,V$ 在真实律 $P$ 中有关，在真实边缘积 $Q$ 中独立。按同一概率核从 $(U,V)$ 生成历史 $A$，只要求
$$
                              U\ \perp\!\!\!\perp\ V\mid A
                                     \quad\text{在 }Q\text{ 下}.    \tag{1}
$$
以下均在含这张历史的概率空间计算。不要求 (1) 在 $P$ 下成立，也不要求 $A$ 与任一端的反号作用相容。每步可依此前全部资料选定一端、原格位置、测量规则及噪声强度，再只依该端真值和此前资料给出回答。历史包含全部已作选择与全部回答。这种交错读取由 Bayes 逐步更新即有 (1)，允许按已知资料决定何时停止。可数步由有界测试的条件均值鞅收敛取得。以下也适用于只在一个端读任意资料的情况。

记 $D_A=I_P(U:V\mid A)$。中间表 $S$ 的真实边缘为 $\pi$。用[两侧的标量函数](relay.md) $F_z(u)=C_{US}(u,z)$ 与 $H_z(v)=C_{SV}(z,v)$，其中 $C_{IJ}$ 取相对转角的归一一荷。$z$ 按 $\pi$ **另行独立**抽取，$F_z,H_z$ 不根据历史改动。置
$$
             R_A=\Re\int E_P\operatorname{Cov}_P(F_z(U),H_z(V)\mid A)
                                                   \,d\pi(z).
$$
这里复协方差为双线性。则
$$
      \boxed{\qquad
          |D_A-R_A|\le C\big(\sqrt{D_A e_t}+e_t\big).
       \qquad}                                                       \tag{2}
$$
特别地，对任何一批容许不同历史的这类实验，若非负权重 $b_i$ 满足 $\sum_i b_i e_{t_i}\to0$，则
$$
               \sum_i b_iD_{A_i}\to0
                   \quad\Longleftrightarrow\quad
               \sum_i b_iR_{A_i}\to0 .
$$
各实验不必独立。若对一荷、负一荷的模一测试 $F,H$ 有单向上界
$\Re E_P\operatorname{Cov}_P(F(U),H(V)\mid A)\le\epsilon$，也得到
$$
                   D_A\le C(t\epsilon+e_t)
$$
因为 $\|F_z\|_\infty,\|H_z\|_\infty\le C\sqrt t$。这些结论没有纳入无法由两端私有资料交错产生、且不满足 (1) 的中间区域读数。

## 独立预测的剩余部分

沿用[互信息的首荷](harmonic.md)，$g=2\Re C_{UV}$ 为实函数，$\|g\|_\infty\le Ct$。在 $L^2(Q)$ 中置
$$
      \mathcal R f=f-E_Q[f\mid U,A]-E_Q[f\mid V,A]+E_Q[f\mid A],
               \qquad r=\|\mathcal R g\|_{L^2(Q)} .
$$
由 (1)，两条件平均可交换，乘积即给定 $A$ 的平均。因此 $\mathcal R$ 是正交投影，去掉可写成两端各加历史的函数之和的部分。还成立
$$
       \boxed{\qquad
            \left|D_A-\tfrac12 r^2\right|
                 +\left|R_A-\tfrac12 r^2\right|
                      \le C\big(r\sqrt{e_t}+e_t\big) .
              \qquad}                                               \tag{3}
$$
这立即给 $r^2\le C(D_A+e_t)$ 及 (2)。

为证 (3)，先只取 $t$ 小使 $|g|\le1/4$。$t$ 有正下界时，$r,R_A$ 有界，且 (1) 给 $D_A\le D(P\Vert Q)\le C$，直接放大常数即可。引入概率
$$
                         L=h Q,\qquad h=1+g .
$$
由第一荷的零均值有 $\int h\,dQ=1$。重要的是
$$
                           D(P\Vert L)\le C e_t .                    \tag{4}
$$
在原两端上，写 $e$ 为联合密度对反号的偶部，$1+w$ 为真实密度对偶部的比。由[半周平均](harmonic.md#先在半周平均下展开)有
$$
             D(eQ\Vert Q)\le Ce_t,\qquad
             \|w-g\|_\infty\le Ct^3 .
$$
由于 $e$ 不变而 $w,g$ 反号，$P=e(1+w)Q$ 相对 $L$ 的熵正是
$$
       D(eQ\Vert Q)+
       E_{eQ} D\!\left(\operatorname{Bern}((1+w)/2)
                   \,\middle\Vert\, \operatorname{Bern}((1+g)/2)\right)
              \le C(e_t+t^6).
$$
两种律加上同一历史通道不改变这份相对熵。这一步仅在加入历史**之前**使用反号对称。

## 条件独立重抽的熵

对任一律 $M$，令 $M^\circ=M_A M_{U\mid A}M_{V\mid A}$，在同一空间保留历史后独立重抽两端。在 $Q$ 下 (1) 给 $Q^\circ=Q$。故
$$
        h^\circ=\frac{dL^\circ}{dQ}
          =\frac{E_Q[h\mid U,A]\,E_Q[h\mid V,A]}{E_Q[h\mid A]},
             \qquad
        h-h^\circ=\mathcal R g+O(t^2).
                                                                    \tag{5}
$$
这是逐点估计，$h^\circ$ 在固定的正上下界内，且 $h^\circ=1+O(t)$。熵链式法则给
$$
 \begin{aligned}
    D(P^\circ\Vert L^\circ)
       &=D(P_{U,A}\Vert L_{U,A})+D(P_{V,A}\Vert L_{V,A})
                                             -D(P_A\Vert L_A)
        \le 2D(P\Vert L),\\
    D_A&=D(P\Vert L^\circ)-D(P^\circ\Vert L^\circ).
 \end{aligned}                                                       \tag{6}
$$
第二行因为 $L^\circ$ 在给定 $A$ 后是乘积。再分解
$$
    D(P\Vert L^\circ)=D(P\Vert L)+D(L\Vert L^\circ)
                   +\int\log(h/h^\circ)\,d(P-L).
$$
对任意有界实测试 $f$ 与概率 $M,N$ 有
$$
 \left|\int f\,d(M-N)\right|
       \le 2\|f\|_{L^2(N)}\sqrt{D(M\Vert N)}
                       +\|f\|_\infty D(M\Vert N).
                                                                    \tag{7}
$$
确实令 $l=dM/dN$，把 $l-1$ 写为 $2(\sqrt l-1)+(\sqrt l-1)^2$ 即可。由 (5)，$\log(h/h^\circ)$ 的 $L^2(L)$ 范数至多 $C(r+t^2)$，上确界至多 $Ct$。所以 (4)、(6)、(7) 给出
$$
                D_A=D(L\Vert L^\circ)+O(r\sqrt{e_t}+e_t).
$$
再展开到二次，
$$
 \begin{aligned}
      D(L\Vert L^\circ)
        &=\tfrac12\|h-h^\circ\|_{L^2(Q)}^2
                          +O(t\|h-h^\circ\|_{L^2(Q)}^2)\\
        &=\tfrac12 r^2+O(t^2 r+t^4),
 \end{aligned}
$$
这里 $r\le Ct$。得到 (3) 第一项。

## 对两次重抽使用同一个测试

令
$$
             M(u,v)=\Re\int F_z(u)H_z(v)\,d\pi(z).
$$
由[一荷乘法 (4)](relay.md#中间表上的近似乘法)，
$\|M-g/2\|_{L^2(Q)}\le C\sqrt{e_t}$，且 $\|M\|_\infty\le Ct$。按定义，
$$
          R_A=\int M\,d(P-P^\circ)
                        =\int \mathcal R M\,d(P-P^\circ).
$$
第二个等号仅用 $(U,A)$、$(V,A)$ 两份边缘均未变。于是
$\|\mathcal R M\|_2\le r/2+C\sqrt{e_t}$，而上确界至多 $Ct$。因 $L,L^\circ$ 对 $Q$ 的密度一致有界，分别按 (7) 把 $(P,P^\circ)$ 换成 $(L,L^\circ)$，结合 (4)、(6) 得
$$
    R_A=\int(\mathcal R M)(h-h^\circ)\,dQ
                      +O(r\sqrt{e_t}+e_t)
        =\tfrac12 r^2+O(r\sqrt{e_t}+e_t),
$$
最后一步由 (5)。这证明 (3)。先去掉两端加历史的部分，使得换测度时所付的是 $r\sqrt{e_t}$，哪怕真实密度本身没有平方矩也足够。
