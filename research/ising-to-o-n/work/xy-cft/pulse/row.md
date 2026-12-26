# 内区补小场后的两次计时

**原格推导，待复核。** 用[内区荷矩](local.md)的假设和记号。另要求 $Q_{2R}$ 内保持原格作用。取 $A=Q_R$，$A^+=Q_{R+2s}$。可用边长 $2R+1$ 的平移盒，固定倍放大条件相应平移。设
$$
        h_i\ge h_0>0,\qquad m_i\ge c_0 a_s\qquad(i\in A^+),
       \qquad \lambda=h_0 a_s,\qquad \lambda s^3\le1 .
$$
这里 $h$ 含所有纵场，内部可以不齐次，外部场可任意大。下文 $m=a_s,\ U=b_s$ 仅是单位，实际磁矩 $m_i,U_i$ 可依点而变。令 $D=T_A$ 是[有序场端间的横路](path.md#在一个标记切开)在 $A$ 的总时间，$T_*=U/\lambda$，$V=|A|$。则
$$
   \boxed{\quad
       \frac{\lambda}{V U^2}\int D^2\,d\mu_{hh}\lesssim 1 .
   \quad}                                                         \tag{1}
$$
由实路两次计时及撤场后的根圈，若 $J=R/s$，
$$
    \boxed{\quad
      \frac{\lambda}{V U^2}
        \sum_{x,y\in A}\langle\sin2\theta_x\sin2\theta_y\rangle_h
                       \lesssim 1+\lambda s^3 J^{3-2D_2+\epsilon}.
    \quad}                                                        \tag{2}
$$
$\epsilon>0$ 任取，特别对 $h_0\le C/(Rs^2a_s)$ 得常数界。这里允许 $h_0$ 任意小，未用 $V\lambda$ 的下界。

## 对数密度和退场

记 $X=\int D^2\,d\mu_{hh}/(VU T_*)$，先在有限图上工作。按[切开一次 (2)](path.md#在一个标记切开)取 $x\in A$、从 $x$ 到一枚实际场端的臂 $\alpha$、余振幅 $p$，使
$$
       d\nu(x,\alpha)=\frac{1}{VU}\,m_x^p\,d\mu_{xh}(\alpha)
                     \quad\text{对 }x\in A\text{ 求和}.
$$
再按 $\mu^p_{xh}/m_x^p$ 读后臂 $\beta$，条件均值记为 $E_x^p$。逆读前臂并接回后臂时，整路测度为 $d\pi=D\,d\mu_{hh}/(2 V U)$，两测度总质量相同且有统一上界，未必等于一。记 $T_B^+$ 为后臂在 $B$ 上的实际时间，故
$$
        \int E_x^p(T_A^+/T_*)\,d\nu=X/4 .
$$
无须在 $A$ 外计时。

若 $p'$ 是整路末振幅，置
$$
       Z=\int_{1/2}^1\sum_i h_i
                   [m_i(th)-m_i^{p'}(th)]\,dt .
$$
由[场强配分比](../conductance/duration.md#磁化损失的指数矩)，整层退场，两个实际场端各付二，故
$$
       \int e^Z\,d\pi=\frac4{VU}\sum_{x\in A} U_x(h/2)\lesssim1,
       \qquad
       \lambda\,\#\{i\in A^+:m_i^p<c_0m/4\}\lesssim Z .            \tag{3}
$$
确实 $m_i(th)\ge t m_i(h)$，对未读完的图也有 $m_i^{p'}(th)\le m_i^p(h)$。第一式上界用[内区同点二荷](local.md#局部磁矩的上盖)。

对 $y\in A$，以 $f_{y,t}$ 表半径 $t$ 至 $2t$ 的均匀环带。由[标记后保留点积](damage.md#固定一对测试点)，对任意 $i,j$ 在 $A^+$ 和 $x\in A$ 有
$$
        \int T_x [G(i,j)-G_{p'}(i,j)]\,d\mu_{hh}
          \lesssim m [P(x,i)+P(x,j)] .
$$
这里 $G$ 是带场复点积，$P(x,i)=\langle\sin2\theta_x\,Y_i\rangle_h$。未削弱图的 $G(y,f_{y,t})\gtrsim g_t$，因内部完整，取 $t\le c_1s$，$c_1$ 固定充分小，由零场留盒即可。对 $x\in A,y\in A,j$ 按 $i=y$、$f_{y,t}(j)$ 求和，注意 $\sum_y f_{y,t}(j)\le1$，用
$$
                    h_0 \sum_{i\in A^+}P(x,i)\le 2U_x(h)
$$
及点积 Ginibre，得
$$
         \int \lambda\,\#\{y\in A:G_p(y,f_{y,t})<c_2g_t\}\,d\nu
                 \lesssim m^2/g_t\lesssim t/s.                    \tag{4}
$$
$c_2$ 取小。行和按普通腿求，不要求两端平移对称。

## 局部化的终点

在 $A^+$ 每处只挑纵场中一份 $h_0$，其它均保留。$\mathcal E$ 表后臂终点是这种选中标签，位置记作 $z$。用[局部时间矩 (5)](local.md#同号两腿及实际场臂)及 Cauchy，得到对 $1\le t\le c_1s$，
$$
 \begin{aligned}
   \int E_x^p\left[\mathbf1_{\mathcal E}
             T^+_{Q_{2t}(z)}/\Gamma_t\right]d\nu
      &\le\frac1{2 VU}
             \int \mathbf1_{\mathcal E}D
                    T_{Q_{2t}(z)}/\Gamma_t\,d\mu_{hh}
                     \lesssim \sqrt X .
 \end{aligned}                                                     \tag{5}
$$
在整路上 $\mathcal E$ 只看有序第二端。确实
$$
     \int \mathbf1_{\mathcal E}(T_{Q_{2t}(z)}/\Gamma_t)^2\,d\mu_{hh}
          = h_0\sum_{z\in A^+}
                  \int (T_{Q_{2t}(z)}/\Gamma_t)^2\,d\mu_{zh}
          \lesssim V\lambda .
$$
这一步替代齐次场下按条数的平移平均，无须先有全场路总时间的分数阶矩。

取 $1\le l\le c_1s$，按边长 $\asymp l$ 分格 $\mathcal B$ 覆盖 $A$，允许有界重叠和固定倍放大。由同一局部时间矩，对充分大固定 $k$，
$$
      \int\sum_{Q\in\mathcal B} T_Q^k\,d\mu_{hh}
                      \lesssim_k V U\Gamma_l^{k-1}.
$$
取 $k$ 次根并用 Hölder 于 $d\pi$，得
$$
   \int E_x^p\!\left[\sup_w T^+_{A\cap Q_{2l}(w)}/T_*\right]d\nu
     \lesssim_k (1+X)^{1/k}(\Gamma_l/T_*)^{1-1/k}.                  \tag{6}
$$
事实上 $\max_Q T_Q=(\max_Q T_Q^k/D)^{1/k}D^{1/k}$，$D=0$ 部分不影响 $\pi$，且 $\int D\,d\pi=X T_*/2$。

## 一枚弱腿的换端

取 $r=\lfloor\rho s\rfloor$，固定 $\rho$ 充分小。对已读前臂定义
$$
       E=\{y\in A:K_p(y,f_{y,r})<c_3 m^2\}.
$$
按[同号裂腿 (4)](local.md#同号两腿及实际场臂)，$H_p(y,v)\lesssim m^2 d_s/d_r$ 于该环带，因 $D_2>2\Delta$，可令此上界小于 $c_0^2 m^2/64$。若中心及过半数环带点在 (3) 的低磁点外，则 $G_p(y,v)\ge m_y^p m_v^p$ 在该半数点上成立，用 $2K_p=G_p-H_p$ 知 $y\notin E$。因此
$$
                              \lambda |E|\lesssim Z.
$$
对不在 $E$ 内的点，
$$
       B_y^p(x,h)
          \lesssim m^{-1} B_y^p(x,f_{y,r})+(U/m)K_p(y,x)
$$
由[单次换端](path.md#一次换端)及局部荷矩。最后一项在 $y\in A$ 上求和用 $h_0\sum_yK_p(y,x)\le m_x^p$。第一项的和由
$$
           \sum_{y\in A} B_y^p(x,f_{y,r})
             \lesssim \frac{m_x^p}{h_0 r^3}
                  E_x^p\!\left[\mathbf1_{\mathcal E}
                                     T^+_{Q_{2r}(z)}\right]
$$
控制。因 $f_{y,r}$ 在 $A^+$ 内且逐点至多 $C/r^3$，正可用所选的 $h_0$ 标签补接。按 (5) 得
$$
          \int E_x^p(T^+_{A\setminus E}/T_*)\,d\nu
                            \lesssim 1+\sqrt X.                   \tag{7}
$$

对 $E$ 从 $t_0=\lfloor c_1s\rfloor$ 起逐次减半到一。将首次满足 $G_p(y,f_{y,t})\ge c_2g_t$ 的点归入 $E_t$，最后一档接收全部余点。写 $d=t/s,\ L_t=\lambda |E_t|$，由 (3)–(4) 得
$$
        \int L_t\,d\nu\lesssim d,\qquad
        \int L_t^k\,d\nu\lesssim_k1\qquad(k\ge1).                  \tag{8}
$$
第一档用 (3)，其常数可依赖 $c_1$。其余档用上一档的失败。

[单弱端分离标记式 (1)](exchange.md#结论)仍适用，$T_E$ 只读 $A$ 内，$h$ 作分母的地方用 $h_0$。端点附近时间期望必须取成
$$
                 J_t=E_x^p[\mathbf1_{\mathcal E}
                               T^+_{Q_{2t}(z)}/\Gamma_t].
$$
确实辅助点仍在 $A^+$，未削弱图上的点态磁矩用[局部上盖 (1)](local.md#局部磁矩的上盖)及同一证明的普通点积比较；原交换中的实际 $\star$ 表示**全部**纵场。辅助短偶极下界只用所选集合上的单偶极下界及跨中心普通点积上界。原交换的 (5) 只需 $h_0\sum_{y\in A} K_p(x,y)\le m_x^p$，其 (7) 中把一枚辅助端对位置求和时同样改为指定的 $h_0$ 子标签。自家辅助端仍强制所标时间在 $Q_{2t}(z)$，其它位置留下的时间只在 $E_t$。此外所有只用未削弱磁化上界的步骤仍可用 $C m$。故 (1) 的常数不依赖 $R/s$，也不要求 $\beta$ 的终点必在 $A^+$。

令 $a_t'=\int E_x^p(T^+_{E_t}/T_*)\,d\nu$。取 $l=\lfloor s d^{1/8}\rfloor$，奇数 $M$ 充分大，再将 $c_1$ 取小，保证 $t/l$ 达到交换所需比例。对标记可能集中者用 (6)，对分离者先用条件矩再用 Hölder，照[稀疏求和 (9)](path.md#稀疏时间的求和)得
$$
    a_t'\lesssim_M
        (1+X)^{1/k}d^{(1-1/k)/8}
          +d^{1/2}(1+a_t'+\sqrt X)^{1/M}.                         \tag{9}
$$
具体地，分离项中 $d^{-16/M}(b_l/U)\lesssim d^{-16/M-1/4}$，由 (8) 取得
$\|L_t^{1-2/M}+L_t^{1+1/M}\|_{M/(M-1),\nu}\lesssim_M d^{1-4/M}$。剩余 $J_t$ 按 (5)。因此用 Young 吸收 $a_t'/2$ 后仍有可求和的正幂。合并 (7)，对所有档求和，取固定 $k>2$，得 $X\lesssim 1+\sqrt X$，即 (1)。

最后[两次计时分解](path.md#与横向二荷的关系)的双直配项至多为 $C b_{1\vee|x-y|_\infty}^2$，因为两条配偶均普通，逐路撤场后可按 Ginibre 补回全格。每行至多 $C R^3 b_R^2$，由 $2D_2<3$。这就给 (2)，不需平移有限图或识别零场周期极限。

## 磁化门槛变化时

当 $0<c_0\le1$ 也随尺度改变，以上各常数均可取为 $C c_0^{-C'}$，$C,C'$ 与 $c_0$ 无关。这里固定[内区上盖](local.md#局部磁矩的上盖)的常数。实际上 (3) 的低磁点数只多付 $c_0^{-1}$，(4)–(6) 不损失。取固定 $\alpha<D_2-2\Delta$、$\alpha>0$，在 (7) 前选 $\rho=c\, c_0^{2/\alpha}$、$c_3=c' c_0^2$，即可使同号矩足够小。在 $r=\lfloor\rho s\rfloor\ge1$ 时，(7) 至多增乘 $C c_0^{-2} b_r/b_s$。若 $r<1$，直接在 $A$ 用 $h_0\sum_y K_h(i,y)\le m_i$ 及 $\langle S_i S_y\rangle_h\le4K_h(i,y)$，由[两次计时](../antibubble/remote.md#一条实色路)得到 (1) 的常数至多为 $C(1+m^2/U^2)$，它只是 $s\lesssim c_0^{-2/\alpha}$ 的固定次幂。$x=y$ 的标记可另用 $T_x^2\le T_x$。在 (8) 中各档的高阶矩用 (3)，也只需固定次幂。其后 $c_1,M,k$ 及所有吸收余量可独立于 $c_0$ 选取，故调整常数仍只有幂次。

在[补全格齐次场](budget.md#补入的场)的场 $v+uH_s$ 中，$0<u\le1$，可在足够大自由盒取 $c_0=c u$。确实 $M(uH_s)\ge u M(H_s)\gtrsim u a_s$，且每次只要求一个固定盒内的磁化下界。此情形两条直配不需使用 (2) 的附加项。先只撤去 $v$，其后在全格纯齐次场上由[行和 (2)](budget.md#补入的场)直接有
$$
       \boxed{\quad
      \sum_{x,y\in A}\langle S_x S_y\rangle_{v+uH_s}
                 \lesssim u^{-C} V s^3 b_s^2 .
       \quad}                                                      \tag{10}
$$
这里 $V=|A|$，采用 (1) 的 $\lambda=u/s^3$，常数不依赖 $R/s$。只使用所引 (2) 的纯齐次场估计，不依赖补全格后的响应结论。
