# 三层嵌套的单向熵收缩与自由盒定心

**研究推导，待复核。** 接[短自由柱的稀有事件检验](entropy.md)。这里只需要从一份给定的输入出发，在短柱上转一次正交坐标表，检查相对熵的下降量。不必先证明稀有事件超收缩，也不必为[单圈信息](jump.md)中的大跳跃另付大于一次熵的矩。

## 短柱上的一次更新

用[短柱 $Q$、长柱 $P$ 和两个正交平方模表](entropy.md#所需的单图估计)，仍取 $5\le N\le7$，$k=N-4$。记
$$
                 D_I=D(P_{X_I}\Vert Q_{X_I}).
$$
取 $I^-\subset I\subset I^+$ 三条居中整截面带，带宽均在 $L/4$ 至 $3L/4$ 之间，每步两侧各加 $w\ge1$ 层。为简明，分别用 $X^-,Y,X^+$ 表这三条带内的相应读数。在短柱的整图上取
$$
          f=\frac{dP_{X^+}}{dQ_{X^+}}(X^+),\qquad dR=f\,dQ .
$$
关键是从 $X^+$ 到 $Y$ 只用短柱自己的条件核。则有
$$
             \boxed{\qquad
         D_{I^-}-C_\beta S/w\le D(R_Y\Vert Q_Y)\le D_{I^+}.
                       \qquad}                                      \tag{1}
$$
右端是数据处理。证明左端，用[内一层的条件密度比 (3)](entropy.md#正交两表只付一段缓冲费)两次，令 $K=C_\beta S/w$，
$$
     \left|\log\frac{dP_{Y|X^+}}{dQ_{Y|X^+}}\right|\le K,\qquad
     \left|\log\frac{dP_{X^-|Y}}{dQ_{X^-|Y}}\right|\le K .
$$
第二式先给 $Y$，因两块正交，仍然恰用余下四维的[逐记录比较](../oneaxis/signed.md#用在更高维的一份记录上)。因 $R_{X^+,Y}=P_{X^+} Q_{Y|X^+}$，有
$$
       D(R_{X^+,Y}\Vert P_{X^+,Y})\le K.
$$
忘掉最外一层 $X$，再以 $Y$ 为首项作熵分解，得
$$
 \begin{aligned}
   E_{R_Y}D(R_{X^-|Y}\Vert Q_{X^-|Y})
    &\le E_{R_Y}D(R_{X^-|Y}\Vert P_{X^-|Y})+K\le2K,\\
   D(R_Y\Vert Q_Y)
    &\ge D(R_{X^-,Y}\Vert Q_{X^-,Y})-2K\\
    &\ge D(P_{X^-}\Vert Q_{X^-})-2K .
 \end{aligned}
$$
末行用 $R_{X^-}=P_{X^-}$，证毕。没有使用相对熵的三角不等式。若只保留最外和最内两个带，正向的密度比不足以控制反向额外读数的熵。

## 定心所需的下降量

允许把 $Y$ 换成短自由柱**整图**的正交平方模表 $Y_{\rm all}$，定义
$$
         \Delta(I^+)=D_{I^+}-
                           D(R_{Y_{\rm all}}\Vert Q_{Y_{\rm all}}).
$$
若取 $0<\epsilon_L\le1$，$\epsilon_L^2\log L\to\infty$，使对上述带有
$$
             \Delta(I^+)\ge \epsilon_L D_{I^+}-b_L,\qquad
              0\le b_L=o(\epsilon_L L\log L),                        \tag{2}
$$
则
$$
             P_L+P_{3L}-2P_{2L}=o(L\log L).
$$
确实由 (1) 和数据处理，
$$
          D_{I^-}\le (1-\epsilon_L)D_{I^+}
                                      +b_L+C_\beta S/w .
$$
把系数放宽为 $\theta=(1+\epsilon_L)^{-1}$，使用[几何分配缓冲](entropy.md#几何分配缓冲)，宽度每次多一个固定倍数，初始常数减半即可。仍得 $D_{I_0}\le C S/(\epsilon_L^2 L)+C b_L/\epsilon_L$，亲和度给出结论。按同页的采样及平移不变态识别，零磁化时三个方向都满足 (2) 即得普通居中自由盒的固定中心结论。

特别地，可在 $D_{I^+}\le t_L=o(L\log L)$ 时完全不检验，取 $b_L=\epsilon_L t_L$ 即可。也可在 (2) 中直接检验 $D(R_Y\Vert Q_Y)$ 对应的差。上述判据只有短柱上的一个确定输入，$R$ 本身不要求是某张铁磁图。

## 单圈的相对熵

使用[带停留时间的圈律](../manyaxis/thin.md)及[单圈信息的记号](jump.md#参数与单圈)，$\alpha=N/2,\ p=k/2$。在 $Q$ 下先给标记区间 $[0,t]$ 的全部圈和标记，记 $\mathcal F_t$，$0\le t\le p$。$Y_{\rm all}$ 由 $\mathcal F_p$ 决定，$X_{\rm all}$ 取最后长 $p$ 的区间的总占用表。令 $a=\alpha-t$，$r$ 是余下的时间表。把 $f$ 作为整份 $X_{\rm all}$ 的函数。记
$$
 \begin{aligned}
      F_a(r)&=E_{a,r} f(X_{\rm all}),\\
      d_a(r)&=E_{a,r}\left[\frac f{F_a(r)}
                                    \log\frac f{F_a(r)}\right],\\
      b_{a,r}(\gamma)&=F_a(r-y(\gamma))/F_a(r),\qquad
                \Psi(x)=x\log x-x+1 .
 \end{aligned}
$$
$E_{a,r}$ 使用剩余长 $a$ 的标记，其中 $X_{\rm all}$ 仍取末段长 $p$。测量只在余表实际出现时进行，$a\ge2$，$a-p\ge1/2$。设
$$
   M_t=E_Q[f\mid\mathcal F_t]=F_a(r),\qquad
           H(t)=E_Q M_t\log M_t,\qquad A(t)=D_{I^+}-H(t).
$$
则
$$
 \boxed{\qquad
       A(t)=E_Q[M_t d_a(r)],\qquad
      -A'(t)=\frac1a E_Q\left[M_t
                      \int\Psi(b_{a,r})\,d\lambda_{a,r}\right].
            \qquad}                                                  \tag{3}
$$
导数式几乎处处成立，$A$ 绝对连续。第一式是条件熵分解，第二式由[指定一圈的鞅计算](jump.md#从一次指定到联合小概率)，仅把幂函数换成 $m\log m$。在每个有限柱上 $f$ 有正下界和有限上界，均可依赖体积；沿路径 $M_t$ 也有这两个界。跳跃由 $M_t$ 到 $M_t b_{a,r}$ 的一阶余项为 $M_t\Psi(b_{a,r})$，无需高次矩。若要使用光滑测试，似然比在平方模上取角配分积分的光滑版本；也可直接用有界逼近。

于是只须有可积非负函数 $B(t),D(t)$，在实际 $f$ 下满足
$$
 \boxed{\qquad
       \frac1a E_Q\!\left[M_t\int\Psi(b_{a,r})\,d\lambda_{a,r}\right]
            \le B(t) E_Q[M_t d_a(r)]+D(t),
       \qquad}                                                       \tag{4}
$$
且
$$
           e^{\int_0^p B(t)\,dt}=o(\sqrt{\log L}),\qquad
           \int_0^p D(t)\,dt=
              o\big(e^{-\int_0^p B(t)\,dt}L\log L\big)
$$
一致适用。事实上 $A(0)=D_{I^+}$，故
$$
      \Delta(I^+)\ge A(p)\ge
         e^{-\int_0^p B(t)\,dt}D_{I^+}-\int_0^p D(t)\,dt .
$$
这就给 (2)。如果只在 $A(t)$ 大于某个 $u_L$ 时有 (4)，还可以对首次达到 $u_L$ 的停止时间作同样估计，但仅由停止前的微分式不能给出 $A(p)\ge u_L$。

## 线性单圈统计的一个充分条件

例如若对短柱上 $2\le a\le\alpha$ 以及 $0<r_i\le1$，有 $K(a)\ge1$ 使无色圈满足
$$
    \log E_{a,r}\exp\left(\frac1{K(a)}
                      \sum_{\gamma\in\eta} g(\gamma)\right)
        \le \frac1{K(a)}\int(e^{g(\gamma)}-1)\,d\lambda_{a,r}
                                                                    \tag{5}
$$
其中 $g$ 为有界实函数且支在总时长离零之处，那么
$$
                   B(t)=\frac{K(\alpha-t)}{\alpha-t-p},
                         \qquad D(t)=0
$$
能用于 (4)。确实由[只测互补标记](jump.md#中等比值的一份熵检验)将 (5) 转到全部非 $X$ 圈，再用 $f/F_a(r)$ 作熵变分。指定一枚非 $X$ 圈后余表公式给相对一阶强度 $b_{a,r}$。最优化时只须 $g=\log b_{a,r}$ 的截断。得到
$$
           \frac{a-p}{a}\int\Psi(b_{a,r})\,d\lambda_{a,r}
                                      \le K(a)d_a(r) .
$$
因此有界的 $K$ 足够，也可允许 $\int_2^\alpha K(a)\,da=o(\log\log L)$。这里没有将 (5) 与[单圈上谱](../manyaxis/flow.md)等同，后者只相当于在原点取二阶项。(4) 只读指定似然比，弱于对全部余表和测试的 (5)，仍待证明。
