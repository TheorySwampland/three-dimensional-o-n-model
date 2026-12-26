# 两处反号已使真实双荷比例的翻边总变化很大

研究推导，待复核。三维最近邻 XY，假设 $\beta_\chi<\beta_c$。沿用[整键删除](../solid/hinge.md)的图，$x=0,y=4R\mathbf e_1$，自由盒 $\Lambda=Q_{AR}$，取固定整数 $A\ge 10$。反号表 $D$ 上的作用为
$$
          \beta\sum_{ij}\cos(\theta_i-(-1)^{\mathbf1_{ij\in D}}\theta_j).
$$
用 $c_D$ 表示此图归一的整数荷余弦期望。只取双荷，
$$
  \begin{aligned}
       H_D&=c_D(2x-2y)+c_D(2x+2y),\qquad
       W_D=c_D(2x-2y)-c_D(2x+2y),\\
       f(D)&=W_D/H_D,\qquad
       B_e(D)=\left.J_e\partial_{J_e}\log H_D\right|_{J\equiv\beta},\\
       S(D)&=\sum_e |f(D)-f(D\triangle\{e\})|.
  \end{aligned}
$$
$B_e$ 对相应反号表中的整条键求导。本文的 $G(u,v),K(u,v)$ 均指同一有限盒中全正的普通及双荷二点。

## 结论

对每个 $\beta_\chi<\beta<\beta_c$，所有充分大的 $R$ 有
$$
      \boxed{\quad
        \max_{|D|\le1} S(D)\ge c R^{1/2},\qquad
        \max_{|D|=1} \sum_{e\notin D} B_e(D\cup\{e\})
                                         \ge c R^{1/2}.
          \quad}                                                     \tag{1}
$$
另有固定 $\epsilon>0$，在一列无界 $R$ 上两式右端均可换为 $c R^{1+\epsilon}$。后一列的证明也适用于两端 $\beta_\chi,\beta_c$。

同时，对任一紧区间 $[b_1,b_2]\subset(\beta_\chi,\beta_c)$，即使取上确界于下文每张有至多两处反号的表，仍有
$$
            \sup_D\int_{b_1}^{b_2}\sum_e B_e(D)\,d\log\beta
                                               \le C\log R .         \tag{2}
$$
顺序是先固定表再积分。(1) 的第二式则对每条边换到各自翻转后的背景再求和。因而[两端的费用](../solid/hinge.md#两种双荷)不能仅用同一背景的总费用控制。这里得到的是实际双荷比的变化，未从[规范协变性](../response/ground.md)单独推出此事。

## 一个或两个反号

取互离的内边 $e=ij$、$g=uv$，都至少有一条绕过该边的单位方格三步路，且路不碰另一条边。常数在任意正紧温区间内一致。有
$$
 \begin{aligned}
    H_{\{e\}}&\asymp K(x,y),\\
    H_{\{e,g\}}&\ge c\,[K(x,y)+K(x,i)K(y,u)],\\
    |W_{\{e,g\}}|&\le C K(x,y).                                    \tag{3}
 \end{aligned}
$$

先说明删去上述一条或两条边，普通图上固定总绝对荷数不超过四的中性荷矩只损失常数倍。对一条边作 Fourier 展开，删边后读数是 $c^-(q+n(i-j))$。由[移动有限单位荷 (4) 的证明](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)，此量关于整数 $n$ 的最大值在 $|n|\le\|q\|_1+1$ 内取得。对这有限多个 $n$，沿三步路逐次移荷用该式，得到至多 $C c^-(q)$。对 $n$ 求和并归一即得所称比较。两条边逐条作即可。

在一个或两个反号的图上，只展开反号边的 $e^{\beta\cos(\theta_i+\theta_j)}$，各阶 Fourier 系数 $I_m(\beta)$ 全正，配分变化有固定倍数界。对 $c_D(2x-2y)$ 只取这些边的零阶，得 $c K(x,y)$ 下界。只有一个反号时，整体转角还说明只能取零阶。对 $c_{\{e\}}(2x+2y)$ 则只取 $-2$ 阶，故上界是
$$
     C c^-(2x+2y-2i-2j)
           \le C' c_{\varnothing}(2x+2y-4i)
           \le C' K(x,i)K(y,i)
           \le C' K(x,y).
$$
第一步用 Ginibre 加回正边再移荷，第二步用[同号四腿](../solid/orthogonal.md#真键上的费用)。最后一步取 $a=x-i,b=i-y$，将[任意背景的三角乘积](../../../ising-to-o-n/work/infrared/charged.md#条件下界)
$c(q+a+b)c(q)\ge c(q+a)c(q+b)$ 对 $q=ja+lb$，$j,l=0,1$ 相乘即可。

两个反号时，对 $c_{\{e,g\}}(2x)$ 在 $e$ 上取 $-1$ 阶，在 $g$ 上取零阶，得下界 $c c^-(2x-i-j)\ge c' K(x,i)$。用的是上面的三步移荷及删边比较。对 $2y$ 交换角色，得 $c' K(y,u)$。由带反号的 Ginibre，
$$
     H_{\{e,g\}}=2\langle\cos(2\theta_x)\cos(2\theta_y)\rangle_{\{e,g\}}
                     \ge2 c_{\{e,g\}}(2x)c_{\{e,g\}}(2y).
$$
这给出 (3) 中第二行。第三行用[单表的路径奇偶式 (3)](../response/cover.md#路和圈)。在整数展开中对每张无向重数表，两个反号荷权的差的绝对值至多为全正双荷的权。按 $\prod \beta^{m_e}/m_e!$ 相加，有 $Z_D|W_D|\le Z_\varnothing K(x,y)$。此处只有两条反号，配分比至多 $e^{4\beta}$。这就证明 (3)。

## 两组选点

取两组候选边 $E_x,E_y$，各有至少 $m$ 条。第一组在 $x$ 附近，第二组在 $y$ 附近，各自取边的一端 $i,u$。假定对任意 $e\in E_x,g\in E_y$，
$$
                K(x,i)K(y,u)/K(x,y)\longrightarrow\infty           \tag{4}
$$
且彼此满足上述三步路条件。则 $f(\varnothing)=1$，$|f(\{e,g\})|=o(1)$，均匀于候选边。由
$$
    1-o(1)\le |f(\varnothing)-f(\{e\})|
                               +|f(\{e\})-f(\{e,g\})|
$$
对两组边平均，得 $\max_{|D|\le1} S(D)\ge c m$。

更直接地，删去 $g$ 后的 $H$ 不超过恢复一条正 $g$ 所得的 $H_{\{e\}}$。因此由 (3)、(4) 及[整键响应的单边积分](../solid/hinge.md#两种双荷)，
$$
         B_g(\{e,g\})\ge e^{-2\beta}
                  \left(1-\frac{H_{\{e\}}}{H_{\{e,g\}}}\right)
                          \ge c .
$$
同样 $B_e(\{e,g\})\ge c$。这给出 (1) 第二式中的下界 $cm$，对每个已选的 $e$ 都可用。另一方面 $H_D\ge c K(x,y)\ge c R^{-16}$ 对这些反号表一致成立，最后用[强段 (5)](../solid/onset.md#每次把子层数加倍)和[双荷的四次方下界](../solid/complete.md#同时横移的子层)。对 $\log H_D$ 积分就给 (2)。

## 全尺度的候选

固定 $\beta\in(\beta_\chi,\beta_c)$。由[严格幂](../xy/endpoint.md#结论)及 $K\le G^2$，可取 $1<p<3/2$ 使 $K(x,y)\le C R^{-2p}$。

令 $r=\lfloor R^{1/6}\rfloor$。当 $|i-x|_\infty\le r$，由[全格倒数和 (2)](../../../ising-to-o-n/work/infrared/inverse.md#结论)知全格普通二点至少为 $c r^{-3/2}$。截到当前盒只损失 $O(R^{-p})$，因为触及删边的普通链可按首先碰到的六个面分组，用[触面反射](../xy/inside.md#带根闭迹与内部二荷)在到边距离 $\asymp R$ 处的轴值控制。故 $G(x,i)\ge c' r^{-3/2}$，$K(x,i)\ge c''r^{-6}$。在 $y$ 端同样成立。各取上述盒内的 $i,u$，令 $e,g$ 为向同一坐标方向走一步的边，均有 $m\asymp R^{1/2}$ 个选择。由 $r^{-12}\ge R^{-2}$ 与 $p>1$ 得 (4)。

## 超线性的候选

现可取整个闭温带。固定充分小的 $\eta>0$，使 $(3+\eta)/p<3$。写 $k(r)$ 为全格轴向双荷。由[双荷盒和发散](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)，在二进半径上 $r^{3+\eta}k(r)$ 无界。选择它的历史纪录 $r$，则 $k(r)\ge c r^{-3-\eta}$，且满足[内部二荷 (1)](../xy/inside.md#外部任意削弱时内部二荷与普通链的时间)，该文的幂可取 $3-\eta'=(3+\eta)/2$。

在 $x$ 周围的 $r/2\le |i-x|_\infty\le r$ 中，全格双荷与 $k(r)$ 一致可比。由[内部二荷 (4)](../xy/inside.md#结论)，只需盒中保留 $x+Q_{M r}$，固定 $M$ 充分大，就有至少 $c r^3$ 个 $i$ 满足当前有限盒中的 $K(x,i)\ge c' k(r)$。同样选 $u$。令 $R=\lceil r^a\rceil$，其中
$$
                        (3+\eta)/p<a<3 .
$$
所需两个大盒均包含在 $\Lambda$ 中，且 $r^{-6-2\eta}R^{2p}\to\infty$。因此有 (4)，且 $m\ge c r^3\ge c' R^{1+\epsilon}$，$\epsilon=3/a-1>0$。这并不说明使总变化很大的背景有很大的本表温度响应，反号后的新增键本身就会支付固定费用。

## 单荷在全正表的反向费用

把 $H,W,f,B_e,S$ 都改用一荷，以下用上标 $(1)$ 区分。对 $e=ij$ 写 $D_e=\{e\}$。在任意固定正紧温区间内，无须假设有开温带，有
$$
 \boxed{\quad
      S^{(1)}(\varnothing)\asymp\sum_e B_e^{(1)}(D_e)
                    \asymp\mathbb E_{xy}[\#\operatorname{Range}(\Gamma)]
                    \ge 4R ,
        \quad}                                                       \tag{5}
$$
其中 $\Gamma$ 是全正图上的普通单链，按两点归一，$\operatorname{Range}$ 取不同格点，不计重访。对 $\beta_\chi\le\beta\le\beta_c$，固定充分大的盒子放大倍数 $A$，在一列无界 $R$ 上还有
$$
               S^{(1)}(\varnothing)\ge c_\eta R^{(3-\eta)/2}
                       \qquad(0<\eta<1).
                                                                      \tag{6}
$$
这里可按固定 $\eta,\beta$ 选 $A$ 及尺度列。

事实上，对 $n=1,2$ 都有单边精确式。令 $a_n(J)=I_n(J)/I_0(J)$，只改变当前反号键的强度，删键期望记为 $c^-$。按整体转角筛选，
$$
 \begin{aligned}
      u_{D_e}&=c^-(nx-ny),\qquad
      v_{D_e}=a_n(J_e)c^-(nx+ny-ni-nj),\\
      B_e^{(n)}(D_e)
          &=\frac{\beta a_n'(\beta)}{2a_n(\beta)}
                             \big[1-f^{(n)}(D_e)\big].
 \end{aligned}
$$
前置常数有正上下界。确实单边 $a_n$ 的导数由[双角平方](../solid/hinge.md#两种荷)有非负展开，乘回配分平方后最低阶 $J^{n-1}$ 的系数严格正。令 $n=1$。对每条边可在实心盒内绕三步，故由上面的移荷与删边比较，
$$
      v_{D_e}/u_{D_e}\asymp
             c_\varnothing(x+y-2i)/G(x,y)
                =\Pr_{xy}\{i\in\operatorname{Range}(\Gamma)\}.
$$
最后是[开迹命中率](../xy/tag.md#一点和两点)，也可用[桥时间公式 (2)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#保留两根普通腿)和命中后时间均匀。特别这个比有统一上界。于是 $1-f^{(1)}(D_e)$ 也与该点命中率可比。可选任一端，按两端平均再求和，度数在三与六之间，得到 (5)。单链必从 $x$ 走到 $y$ 给最后的下界。

证明 (6)。取上节的纪录半径 $r$，这次令 $R=2r$。记 $F=r^3\sqrt{k(r)}$。在全格自由极限的普通桥中，置 $L=\sum_{i\in Q_r}T_i$，$T_i$ 为单点时间。由[有限距离桥的三点比较 (1)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)，在 $r/2\le |i|_\infty\le r$ 有 $\mathbb E_{xy}T_i\ge c\sqrt{k(r)}$，因为 $|y|_\infty=8r$，三个距离均为这一尺度的固定倍数。故 $\mathbb E_{xy}L\ge c F$。另一方面[任意外端的上矩 (5)](../xy/inside.md#结论)给 $\mathbb E_{xy} L^2\le C F^2$，这里先用充分大奇数矩，且该文的 $\bar v$ 与全格 $G(x-y)$ 可比。

离开 $\Lambda$ 的桥概率至多 $C/A$，由普通链触面反射和[尺度下降](../xy/inside.md#结论)。故选择 $A$ 充分大，由 Cauchy，完全留在盒内的桥对 $\mathbb E_{xy}L$ 仍至少贡献 $c F/2$。这些步列和时间换到自由盒后未归一的权不减，因[剩余真空比](../xy/count.md#真空配分的逐系数比较)随删边而增加，且归一所用普通二点不增。这里也可先在更大的有限盒使用上矩和触面界，再送外盒到全格。最后由 $L\le\#\operatorname{Range}(\Gamma)$ 和 $F\ge c r^{(3-\eta)/2}$ 得 (6)。
