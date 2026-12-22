# 有序长柱的扩散、稀荷和绕数

三维最近邻单位球面铁磁，固定有限整数 $N\ge2$，固定有序点 $m>0$。零场，周期正方截面边长 $L$、面积 $A=L^2$，$\rho=m^2/A_T$ 为体刚度。$E_q$ 是单个平面整数荷 $q$ 的首能量，相对于无荷真空。以下为研究证明，待复核。

## 无穷时间

在任意 $L\to\infty$ 上有
$$
 \boxed{\begin{aligned}
        E_q &\sim\frac{q(q+N-2)}{2\rho A},\qquad
        E_q-E_{q-1}\sim\frac{2q+N-3}{2\rho A}
                                  &&(1\le q=o(A)),\\
     g_L(\mu)&\sim\rho\mu^2/2
                                  &&(\mu\to0,\ A|\mu|\to\infty),
 \end{aligned}}                                                      \tag{1}
$$
其中 $g_L(\mu)=A^{-1}\max_q(\mu q-E_q)$。负荷取绝对值，多平面分别指定荷的首能量取 $q=\|\mathbf q\|_1$。

由[周期压强 (1)](thermal.md)，正交和面对角两种[热迹条件 (1)](../cylinder/frequency.md#热迹条件与结论)在所有这些 $N$ 上都满足。故[扩散系数定理](../cylinder/coefficient.md#定理)给出 $q=o(L)$ 的能量式，及真空层平均 $M_j$ 的
$$
 \boxed{\quad
      M_{\lfloor At\rfloor}/m\ \Longrightarrow\
          \text{平稳球面布朗运动，生成元 }(2\rho)^{-1}\Delta_{S^{N-1}} .
       \quad}                                                        \tag{2}
$$
同理，[给定过去的切向布朗运动 (2)](../cylinder/tangent.md#结论)对全部 $1\ll j\ll A$ 成立，无分量数附加条件。凡只用真空方向过程及原有其它假设的结论，如[固定荷首态](../cylinder/charge.md)、[指定路径](../cylinder/circle.md)，在各自原有范围可取 $b=1/(2\rho)$，无需沿宽度选子列。这里尚未用 (2) 在 $N\ge5$ 断言全部热谱的迹范数收敛。

为从 $o(L)$ 跨到 $o(A)$，用[有限截面倍荷式 (3)](../cylinder/cubic.md#一有限图的倍增)，该式适用于所有 $N\ge2$，与该文的三次增压假设无关。取 $q\ge\sqrt L$，选二次幂 $D$ 使 $\sqrt L\le q/D<2\sqrt L$，置 $p=\lceil q/D\rceil$。由整数凸性及对称性，
$$
           E_q\le E_{Dp}\le D^2 E_p
                      \le (1+o(1))\,q^2/(2\rho A).
$$
下界用[小偏移倍增 (5)](../cylinder/spectrum.md#一有限截面自身的真空)，这一步要求 $q=o(A)$。固定荷直接相减，发散荷取 $(1\pm\epsilon)q$ 两侧割线再令 $\epsilon\downarrow0$。多荷按[合并定理](../../continuity/charge-sum.md)。取 $q$ 最接近 $\rho A|\mu|$ 得 $g_L$ 下界，上界仍用小偏移倍增。证明了 (1)。

## 有限时间

令时间周期 $a\to\infty$，$W$ 是一组指定正交平面的绕数向量。取 $q=\|\mathbf q\|_1\to\infty$，$x=q/A\to0$，$r=\min(a,L)$，令 $\alpha$ 为[周期压强 (1)](thermal.md)的指数。若
$$
                         a x^2 r^{1+\alpha}\to\infty,                \tag{3}
$$
则
$$
 \boxed{\qquad
   -\log\Pr(W=\mathbf q)\sim -\log\Pr(\|W\|_1\ge q)
                     \sim \frac{a q^2}{2\rho A}.
          \qquad}                                                    \tag{4}
$$
特别在 $a\asymp L$ 时允许 $L^{1-\alpha/2}\ll q\ll L^2$。

事实上对任意固定 $0<\delta<1$，真空热迹的对数满足
$$
       H_L(\lfloor\delta a\rfloor)\le C_\delta A r^{-1-\alpha}
                                        =o(a A x^2) ,
$$
由 (1) 的压强界用于 $\lfloor\delta r\rfloor$ 步，再用单调性。这里 (3) 保证 $a A x^2$ 发散，因为 $A r^{-1-\alpha}\ge L^{1-\alpha}$。按[绕数与首能量比较 (3)](../../continuity/heat-cost.md#二立方体中单个绕数事件)，精确荷在分子保留首值，整个尾部在分子留下 $\lfloor\delta a\rfloor$ 步计热迹，其余步用 $E_q$ 计范数。由 (1) 再送 $\delta\downarrow0$ 得 (4)。

## 一个平面的选态

当只指定一个平面且 $1\ll q\ll A$，先取无限时间，或者在 (3) 下令两尺寸一起趋于无穷，则定荷局部极限为磁化方向在该平面均匀的零场纯态混合。圆周由[定荷局部分类](../../continuity/charge-box.md#结论)直接得到。其余分量由[等号选择方向](../../continuity/charge-ordered.md#三等号确定磁化方向)，其中带单点扰动的上界 (3) 不要求偏移相对于宽度的下界，取等所需的输入正是本页 (1) 或 (4)。倍增至固定参数后可由切边得到与偶宽相同的体极限，所以允许奇宽。对有界荷取无限时间时用[固定荷的球面权 (1)](../cylinder/direction.md#结论)。

据此，[稀荷长柱圈长 (1)–(2)](../../continuity/charge-length-limit.md#定理)在原来的 $N\ge3$ 和先送时间的次序下，只需 $1\ll q\ll A$。所用单点和键的两种读数均有上述单平面极限，结合该文的[圈长与荷分拆](../../continuity/charge-length.md#结论)即得。分别指定多个荷时的圈长结论只用分拆，不在此步推断多平面各自的磁化比例。
