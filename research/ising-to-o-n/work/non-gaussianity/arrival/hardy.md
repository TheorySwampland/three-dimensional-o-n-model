# 给定振幅后的磁核在相隔许多尺度时的矩下界

**研究推导，待复核。** 取三维最近邻零场铁磁球面、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)、W 及[纯牛顿可积二荷纪录](../plateau/selector.md)。先送周期体积再送格距。用径向 Hardy 势估计条件磁响应的矩，给出[振幅厚点](../thickness/point.md#三种取点)的一种定量补充。只在极限中作指数倾斜，对格点张量的强正势不要求一致可积。

## 结论

选真非空色子块 $A$，$d=\dim A$，$X$ 是其中任一实色，含 $\sqrt 2$。在全格点给出 $a_i=|\operatorname{proj}_A s_i|^2$，令
$$
   K_R(f,h)=\mathbb E[X_R(f)X_R(h)\mid a],\qquad
        X_R(f)=\frac1{R^3\sqrt{g_R}}\sum_i X_i f(i/R).
$$
特别 $d=1$ 时，$K_R$ 只平均给定振幅后的铁磁 Ising 符号。也允许再给出各实轴的绝对值、任意批次按绝对值生成的独立 $X$ 轴 FK 表中的一张，但不读该色的块号。在给出该张表时 $K_R$ 用相应的块号均值。以下写 $K$ 为任一共同子列极限。

取两枚非负非零光滑窗，$f$ 支在 $2<|x|<3$，$h$ 支在 $|x|<1/2$，令
$$
       h_r(x)=r^{-5/2}h(x/r),\quad
       G(x)=|x|^{-1},\qquad 0<r<1/2 .
$$
原尺度及中心均可按牛顿磁单位任意变换。记
$$
   a_j=j+\tfrac12,\qquad
   b_j(u)=a_j-\sqrt{a_j^2-u},\qquad
   F(u)=\frac12\sum_{j\ge0} b_j(u)^2 .
$$
对 $1<q<\infty$，$p=q/(q-1)$，$0<u<1/(4p)$，有
$$
 \boxed{\begin{aligned}
       c\,r^{q/2-D_q(u)}&\le\mathbb E K(f,h_r)^q
                                          \le C r^{1/2},\\
         D_q(u)&=q b_0(u)+d q F(u)-d(q-1)F(pu) .
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖母窗、$q,u,d$。因 $F(u)=O(u^2)$，任一固定 $q,d$ 都能取到正增益。对单轴 $d=1$，以 $q=2,\ u=117/1000$ 得
$$
         \mathbb E K(f,h_r)^2 \ge c r^{0.785} .                     \tag{2}
$$
确实 $b_0(u)>0.1353$，在 $j\le10$ 求和得 $F_{\le10}(u)>0.01062$、$F_{\le10}(2u)<0.07574$。余项 $F_{>10}(2u)$ 至多
$(2u)^2\sum_{j>10}a_j^{-2}/(2\cdot1.99^2)<0.00070$。

给出全 FK 表时，[两球间的计数 (2)](halo.md#结论)给 $\Pr\{K(f,h_r)>0\}\le C\sqrt r$，只须用有限多枚小球覆盖外窗。因 $\mathbb E K(f,h_r)\asymp\sqrt r$，由 Hölder 可将 (1) 的下界改成 $c r^{1/2}$。只给出振幅而不读开边时，尚未得到这个较强结论。

## 振幅提供的测试

令 $\Phi_1,\dots,\Phi_d$ 为 $A$ 内的独立牛顿高斯场，$\Phi_1$ 对应于 $X$。对有界紧支势 $V$ 写
$$
                P_A(V)=\frac12\sum_{i=1}^d\int V{:}\Phi_i^2{:}.
$$
沿同一极限，
$$
          \mathbb E[K(f,h_r)e^{P_A(V)}]
            =\mathbb E[\Phi_1(f)\Phi_1(h_r)e^{P_A(V)}] .           \tag{3}
$$
此处用到的 $V$ 都满足 $e^{P_A(V)}$ 在某个大于一次的平均范数下有限。事实上[单块磁平方恢复 (3)](../thickness/square.md#实际时间是振幅读数的增量)给出用 $a$ 的读数在取限以后逼近整个 $P_A$ 的方法。因此先用有界 Lipschitz 函数时，条件均值定义即给 (3)。格点下只需平滑紧支测试，极限中 $G^2$ 局部可积，容许用同一紧区内有界的光滑逼近改为几乎处处连续的 $V$。再对指数作截断，用磁窗高矩放开即可。

顺便证明 (1) 上界。在给出绝对值及一张 FK 表以后，写 $\overline K_R$ 为条件二点。块号展开给任意正奇数 $m$ 的逐项不等式
$$
             \overline K_R(f,h_r)^m
                    \le \widehat{X_R(f)^m X_R(h_r)^m},
$$
因为左端只保留了指定的 $m$ 对端点各自同块的项。对只读振幅的版本用 Jensen 后同样成立于平均。取极限，右侧每个高斯配对至少有一线跨两球，故期望为 $O_m(\sqrt r)$。用 $m=1$ 及充分大的奇数 $m$ 插值得上界。

## 球谐展开后的行列式

取
$$
      V_r(x)=\frac{\mathbf1_{\{r<|x|<1\}}}{4\pi|x|^2},
                      \qquad T=\log(1/r).
$$
则对 $0<u<1/4$，
$$
            \log\mathbb E e^{P_A(uV_r)}
                               =d\,T F(u)+O_{d,u}(1).             \tag{4}
$$

以单位球面的概率面积元 $d\sigma$ 和 $x=e^{-s}\omega$ 作坐标。协方差夹两份 $\sqrt{V_r}$ 的算子变为 $[0,T]\times\mathbb S^2$ 上的核
$$
         \frac{e^{-(s+t)/2}}{|e^{-s}\omega-e^{-t}\omega'|}.
$$
在第 $j$ 次球谐上，按 Legendre 生成式及球谐加法公式，此核成为平移核限制
$$
             B_j(s,t)=k_j(s-t),\qquad
             k_j(v)=\frac{e^{-a_j|v|}}{2a_j},
$$
重数 $2a_j$。确实对 $s>t$ 取 $\rho=e^{-(s-t)}$，核为 $\sqrt\rho\sum_j\rho^j P_j(\omega\cdot\omega')$，每个 $P_j$ 给球谐正交投影除以 $2j+1$。

于是算子范数至多四，Hilbert–Schmidt 范数平方为 $O(T)$。对单色的 Wick 二次型按本征值 $\lambda$ 展开，每项为 $\lambda(Z^2-1)/2$，$Z$ 是相互独立的标准正态。故 (4) 左侧除以 $d$ 等于
$$
         \frac12\sum_{j\ge0}2a_j
                \sum_{m\ge2}\frac{u^m}{m}\operatorname{Tr} B_j^m .
$$
迹可以用全线卷积代替，
$$
       0\le T k_j^{*m}(0)-\operatorname{Tr} B_j^m
                                      \le C m a_j^{-2m}.
$$
事实上在首尾相接的 $m$ 个增量里固定前 $m-1$ 个，起点可取的长度为 $T$ 减掉部分和跨度再截到非负。损失至多各增量绝对值之和。对每一项用 $\||v|k_j\|_1=a_j^{-3}$，另一个增量用 $\|k_j\|_\infty=(2a_j)^{-1}$，其余各付 $\|k_j\|_1=a_j^{-2}$，即得。总误差可求和。

全线 Fourier 乘子为 $(a_j^2+\xi^2)^{-1}$，所以每个 $j$ 的一次系数为
$$
 \begin{aligned}
  &a_j\int_{\mathbb R}\!\left[-\log\left(1-\frac{u}{a_j^2+\xi^2}\right)
                                  -\frac{u}{a_j^2+\xi^2}\right]
                                                     \frac{d\xi}{2\pi}\\
  &\qquad=a_j\left(a_j-\sqrt{a_j^2-u}-\frac{u}{2a_j}\right)
                                =\frac12 b_j(u)^2 .
 \end{aligned}
$$
对 $u$ 求导即可核对积分。相加给 (4)。

## 连接两个磁端

按 (4) 中的指数归一，$\Phi_1$ 仍中心高斯，其二点核为 $G_u=(G^{-1}-u V_r)^{-1}$。这由同一组本征坐标配方，亦即
$$
     G_u(f,h_r)=G(f,h_r)+u\left\langle
       \sqrt{V_r}\,G f,(I-u\sqrt{V_r}\,G\sqrt{V_r})^{-1}
                                      \sqrt{V_r}\,G h_r\right\rangle .
$$
逆算子保非负，因为上节的算子范数界可作 Neumann 展开。在球柱坐标中，两边向量分别逐点可比于
$e^{-s/2}$ 和 $e^{-(T-s)/2}$。这是因两份势分别可比于一和 $\sqrt r/|x|$，坐标变换再乘 $e^{-s/2}$。又 $G(f,h_r)\asymp e^{-T/2}$。所以只需处理球谐零次项。

写 $a=1/2$，$b=\sqrt{a^2-u}$，令
$$
      y(s)=e^{-a(T-s)}+u\int_0^T k_0(s-t)y(t)\,dt .
$$
由 $2a=1$，上面的 $G_u(f,h_r)$ 与 $y(0)$ 可比。此积分式给
$$
           y''=b^2y,\qquad
        y'(0)=ay(0),\qquad y'(T)+ay(T)=2a .
$$
代入 $y(s)=y(0)(\cosh(bs)+(a/b)\sinh(bs))$ 得
$$
                G_u(f,h_r)\asymp_u e^{-bT}
                                      =r^{1/2-b_0(u)} .             \tag{5}
$$
最后由 (3) 和 Hölder，
$$
       \mathbb E K(f,h_r)^q
        \ge G_u(f,h_r)^q
             \frac{(\mathbb E e^{P_A(u V_r)})^q}
                  {(\mathbb E e^{P_A(pu V_r)})^{q-1}} .
$$
代入 (4)、(5) 即得 (1)。

## 只给出振幅时的磁测度维数

固定非负光滑紧支窗 $f$。将 $K(f,h)$ 对第二端写成正测度 $M_f(dy)$。这是因为有限图有非负二点，按可数紧盒与包络窗取共同极限即可，且 $\mathbb E M_f(dy)=G f(y)\,dy$。该测度几乎处处集中在 Hausdorff 维数至多
$$
             3-\sup_{0<u<1/4}\{u-dF(u)\}                            \tag{6}
$$
的随机集合上。单轴时取 $u=0.22$ 给出严格小于 $2.84$ 的上界，用同 (2) 的十级截断可得 $F(0.22)<0.06$。这里说的是测度的承载集，不是闭支撑。

只需在固定紧盒内、远离 $f$ 支撑处证明。一般 $f$ 可按正权分拆成有限份。具体对某个网格将 $f$ 以光滑单位分解分成直径至多 $\epsilon$ 的有限份，对每份只保留距其支撑至少 $\epsilon$ 的区域。其余测度总量的均值为 $O_f(\epsilon^2)$，因每个源点只付 $\int_{|x|\le2\epsilon}G(x)\,dx$。放开 $\epsilon$ 的可数序列即足够。

在所论区域取边长 $r/10$ 的网格，$T=\log(1/r)$，各胞中心为 $z$。以 $P_z$ 记作用在以 $z$ 为心、内半径 $r$、外半径 $b$ 的 Hardy 势上的 $P_A$，$b>0$ 固定且小于源点距离的一半。取 $h_{z,r}$ 为前文 $h_r$ 平移到 $z$，母窗在半径 $1/8$ 内至少为一。在以 $K(f,h_{z,r})$ 为权、除以均值以后的律上，
$$
             \mathbb E_{z,r} P_z=T+O(1),\qquad
                \operatorname{Var}_{z,r} P_z=O(1+T).
$$
确实令 $h$ 径向。势也径向，对指数矩的计算中可将 $f$ 换成绕 $z$ 的球平均，故球柱两端向量同上节的指数函数成正比。由牛顿球壳公式，$G_u(f,h_{z,r})/G(f,h_{z,r})$ 恰为 $y(0)e^{a(T+\log b)}$，积分区间长度换成 $T+\log b$。取对数后与 $b_0(u)(T+\log b)$ 的差在零附近有一致有界的首两阶导数，可直接代入上节的双曲函数解核对。再由 (3) 乘入原律的指数矩，其对数在零点一阶导为零、二阶导为 $O(1+T)$，即得所述估计。

给 $\epsilon>0$，当 $P_z<(1-\epsilon)T$ 时丢弃该胞。由所述方差，丢弃部分的 $M_f$ 质量均值至多为
$$
           C_\epsilon\sum_z r^{5/2}\,\mathbb E K(f,h_{z,r})/T
                                        \le C_\epsilon/T .
$$
取 $T=m^2$，故该测度几乎处处的点最终总在保留胞内。另一方面用 (4) 在原律下计算，保留胞数期望至多
$$
           C_{u,b}\exp\{T[3-u(1-\epsilon)+dF(u)]\}.
$$
因此任意严格大于方括号内数值的次幂下，保留胞直径幂之和的均值在这些层上可求和。由上极限覆盖并取可数的 $\epsilon\downarrow0$、$u$ 趋向最优值，得 (6)。
