# 每个磁质量在连续角流谱中的份额

**研究推导，待复核。** 三维最近邻零场，任意固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的热力学极限。沿[磁质量计数](count.md)的自身方差定标磁场子列假定四点 Wick，允许另有接触项。这里用[实时间脉冲](../continuation/next/ward.md)和[频率消去接触](../frequency/projection.md)，从足够稀疏的质量支撑识别全部原子的电荷，不对磁质量权本身要求指数尾。

## 结论

时间轴记作第零轴，角流用弧度规范，
$$
          j_i(x)=\beta_*(s_x^1 s_{x+e_i}^2-s_x^2s_{x+e_i}^1),\qquad
          C_J(n)=-\nu(j_0(0)j_0(ne_0)),\quad n\ge1.
$$
假定沿当前列
$$
           H_R(\delta)=\max_{1\le n\le R}(n/R)^\delta n^4 C_J(n)
                           \longrightarrow H<\infty .              \tag{1}
$$
先取 $0\le\delta<1$。则磁质量测度 $\mu$ 的支撑 $S$ 满足
$$
 \boxed{\qquad
        \sum_{m\in S}\frac1{1+m}<\infty,\qquad
        \#(S\cap[0,L])\le C H (1+L)^\delta .
       \qquad}                                                      \tag{2}
$$
特别地，去掉了[原矩阵计数](../continuation/next/ward.md#矩阵检验及尾部条件)中这一范围的多项式稠密性前提。对[正时间角流谱](../frequency/mass.md#法向分量)的每份聚点 $\rho$ 都有
$$
 \boxed{\qquad
       d\rho(M)\ \ge\
              \sum_{m\in S}\frac1{8\pi}
                       \left(1-\frac{4m^2}{M^2}\right)_+ dM .
       \qquad}                                                      \tag{3}
$$
$m=0$ 项表示整个正轴上的常密度。若 $1\le\delta<2$，则在另给 (2) 的第一项后，其余结论照样成立。全程用谱测度，不要求所有角流矩存在共同极限。

## 从历史界到可和的支撑

先设 $\delta<1$。用[全分量角流矩阵](../../../../phase-diagram/work/neutrality/edge.md)的低质量测度 $\sigma$。法向公式给
$$
    \sigma([0,1/n])\lesssim n^3 C_J(n)+C n^{-3/2}
                   \lesssim (1+H_R(\delta)) R^\delta n^{-1-\delta},
                     \qquad 1\le n\le R .
$$
以 $D=\ell R$，$0<\ell\le1$ 固定，估计
$$
           c(1/D)\lesssim
              \int\frac1{1+D^2m^2}\,d\sigma(m)+O(D^{-2}) .
$$
$[0,1/D]$ 用上一界，其余按 $Dm\asymp2^j$ 分档，取 $n\asymp D/2^j$ 且 $1/n$ 盖住当前档。只需另乘可和的 $2^{-j(1-\delta)}$。故 $U(\ell)\lesssim_\delta (1+H)\ell^{-\delta}$，按[近线性计数 (1)](count.md)即得 (2) 的第一项。这里整数取整可在固定倍半径内向小取。

下文只假定 (1)、$0\le\delta<2$ 和 (2) 的第一项。若 $\delta=0$，在需要严格正指数的能量估计处可任取一份 $\delta'\in(0,1)$ 作上界，最终计数仍用原 $\delta$。$S$ 在每个有界段内有限，故 $\mu$ 为纯原子测度。记 $\mu_m=\mu(\{m\})$。

## 裁到单个质量所需的短脉冲

固定任意 $m\in S$。在 $S$ 上用实多项式 $P_j(u^2)$ 逼近 $\mathbf1_{\{m\}}(u)/\sqrt{\mu_m}$，对其它正质量逐个乘入 $1-u^2/n^2$，若零是需要消去的另一枚质量则再乘 $u^2$，最后于 $u=m$ 归一。部分乘积在 $m$ 的绝对值收敛到非零数。因而
$$
     |P_j(u^2)|\le C_m e^{\Omega(u)},\qquad
     \Omega(u)=\log(1+u^2)+\sum_{n\in S,\ n>0}\log(1+u^2/n^2).
$$
$\Omega$ 非负不减，由换元及 (2) 的第一项，
$$
                   \int_1^\infty\frac{\Omega(u)}{u^2}\,du<\infty ,
                 \qquad \Omega(u)=o(u).
$$

对任意 $a>0$ 可取非负实偶光滑窗 $\psi$，积分一，支在 $(-a,a)$，满足
$$
                |\widehat\psi(E)|\le C_a
                    e^{-4\Omega(E)-\log^2(2+E)},\qquad E\ge0 .      \tag{4}
$$
事实上，对每个足够大的 $l$，取 $\lceil C[\Omega(2^{l+2})+l^2]\rceil$ 个独立的 $[-2^{-l},2^{-l}]$ 均匀变量。半宽合计收敛，取足够晚的开始层使总和小于 $a$。在 $2^{l+1}\le E<2^{l+2}$ 时该层每个特征函数的模至多 $1/2$。取数值常数 $C$ 足够大，得到 (4)，再由 Fourier 反演取总和的光滑密度。这里每次先固定脉冲再取多项式极限。

## 缝流在两粒子上的投影

采用[缝流向量](../frequency/pulse.md#声明) $b_R(\xi)$ 和能量 $\mathcal H_R=-R\log T$，$\xi$ 为切向平面上的光滑紧支角速度。连续单色的一粒子空间用
$$
       d\gamma(u,\mathbf p)=d\mu(u)
               \frac{d^2\mathbf p}{(2\pi)^2\,2E_u(\mathbf p)},\qquad
       E_u(\mathbf p)=\sqrt{u^2+|\mathbf p|^2}.
$$
两粒子分取颜色一、二，张量积用独立变量 $(u,\mathbf p),(v,\mathbf q)$，总能量 $\mathcal H=E_u(\mathbf p)+E_v(\mathbf q)$。在此空间上，缝流的投影给广义向量 $\mathcal B_\xi$。对任意 $\delta<s<2$，
$$
  \begin{split}
    \|\mathbf1_{\{\mathcal H\in dE\}}\mathcal B_\xi\|^2
                         &\le d\lambda_\xi(E),\\
    \|(1+\mathcal H)^{-s/2}\mathcal B_\xi\|
                         &\le C_s\|\xi\|_{C^1},
  \end{split}                                                       \tag{5}
$$
其中 $\lambda_\xi$ 为[缝流反射谱 (3)](../frequency/mass.md#缝流的反射谱)，常数允许依赖角速度支撑大盒及 (1)。

说明 (5) 的实现。先在正欧氏深度的两枚异色磁腿上投影。由分离四点 Wick，极限 Gram 正是上述张量积，点向量的各因子为 $e^{-t E_u(\mathbf p)+\mathrm i\mathbf p\cdot z}$。两点互离即可，任一时空开盒内的向量张成稠密子空间，由正深度的解析性及 Fourier、Laplace 唯一性。乘正深度转移的缝流范数有界，取共同子列，按[能量带投影 (3)](../frequency/projection.md#缝流作为广义向量)的 Gram 论证得到 (5)。具体地，正深度缝流可先乘任意 $e^{-\mathcal H_R}$ 的多项式再投影，投影范数平方不超过真实谱积分，在紧能带上按连续逼近即得首式。负能量矩上界用[两次时间差分](../frequency/history.md#有限负能量矩)和该文的质量表示。这里仅把第二色与第一色视作可区别的腿，未要求磁场由一张平面线性预测。

取切向光滑实窗 $f,g$，支撑互离，$\xi$ 在两窗的邻域分别恒为 $\xi_f,\xi_g$。用 $Y_m(f,g)$ 表三维 Yukawa 核在零时间的两窗配对。设
$$
       a_m(f)(u,\mathbf p)=
                  \mathbf1_{\{m\}}(u)\,\widehat f(\mathbf p)/\sqrt{\mu_m}.
$$
则有
$$
          \mathcal B_\xi(a_m(f)\otimes a_n(g))
               = \tfrac12\mathbf1_{\{m=n\}}
                            (\xi_g-\xi_f)Y_m(f,g).                  \tag{6}
$$
对实测试取实内积，复化后作多线性延伸。

确实，在两窗内各取一枚磁点，加任意固定的 $P(R^2\Delta),Q(R^2\Delta)$，再按窗平均。由[跨层脉冲 (3)–(8)](../continuation/next/ward.md#先对跨数层的磁词传递角作用)，对支撑足够小的实偶光滑时间窗 $\psi$，积分一，
$$
 \begin{aligned}
 \mathcal B_\xi\!\left(\widehat\psi(\mathcal H)
      P(u^2)Q(v^2)\widehat f(\mathbf p)\widehat g(\mathbf q)\right)
       =\frac{\xi_g-\xi_f}{2}
          \int P(u^2)Q(u^2)Y_u(f,g)\,d\mu(u).                       \tag{7}
 \end{aligned}
$$
该证明中的支撑小度只用两个磁端和角速度梯度的最小间距，可在两窗上统一选取。各磁点的负能量矩按该文 (7) 控制，积分用三角不等式。为把脉冲配对左端传到 (5)，先对谱乘子用正时间指数乘 $e^{-\mathcal H_R}$ 的多项式。每个相应正深度磁积的范数和与稠密族的内积都有正确分离极限，由该文的差分估计即得，故在反射空间中可用稠密族强逼近。再以两侧固定负能量矩及快速下降把谱乘子换回 $\widehat\psi$。常数只须对每对固定多项式成立。

先在 (7) 中取 (4) 的一枚脉冲，再令多项式分别逼近两枚指定质量的归一指示。(5) 中带正权的测试范数收敛，因为 (4) 可同时支付两份 $e^{\Omega}$ 和任意固定能量幂。右端由两窗正距给的指数下降及 $\Omega(u)=o(u)$ 支配。最后令 $a\downarrow0$。投到固定质量后，两份切向光滑窗的张量已在每个能量幂的定义域内，故可用 $|\widehat\psi|\le1$ 去掉脉冲，得到 (6)。没有令磁点从同层彼此靠近。

## 全部切向窗

对固定 $m,n$ 及任意光滑紧支窗有
$$
 \boxed{\quad
     \mathcal B_\xi(a_m(f)\otimes a_n(g))
       =\tfrac12\mathbf1_{\{m=n\}}
                   [Y_m(f,\xi g)-Y_m(\xi f,g)] .
        \quad}                                                      \tag{8}
$$
给出[两种接触消去](../frequency/projection.md#两种接触的消除)在这里的参数。先使 $f,g$ 互离。由 (6)，差分布只支在 $\xi$ 的位置等于任一磁点处。取 $\xi$ 只靠近第一窗。把 $\xi$ 与 $f$ 分别乘 $e^{\mathrm i P e\cdot z}$ 和 $e^{-\mathrm i P e\cdot z}$，$|e|=1$。差是 $P$ 的多项式，因为分布在固定紧集上阶数有限，指数的相位在所余对角上为零。

右端调制后为 $O(1)$。左端为 $o(P)$，由[一高一低的频带](../frequency/projection.md#一高一低的质量)即可。具体地，两腿的范数之积为 $O(P^{-1/2})$，在 $|E-P|>P^\epsilon$ 外带上乘固定能量幂仍比任意负幂小，因为两个质量已固定。带内的 $\lambda_\xi$ 积分只需切向动量在调制中心的 $P^\epsilon$ 邻域，故角流质量 $M\le C P^{(1+\epsilon)/2}$。由[质量增长 (1)](../frequency/mass.md#法向分量)，积分为 $O(P^{1+(1+\epsilon)(1+\delta')/2})$，其中 $\delta<\delta'<2$。取 $\epsilon$ 足够小，开根乘 $P^{-1/2}$ 即得所需小量。故多项式为常数。先让未调制的 $\xi$ 在第一窗上恒为一，常数由 (6) 为零。再预调 $f$，使指定频率下 $f$ 还原，即得到第一窗上的任意相位，Fourier 叠加即可。第二窗同理。

剩下的差只支在两枚磁点重合处，对 $f,g$ 作相反调制仍是多项式。左端由 (5) 至多 $O(P^{s/2-1})=o(1)$，右端由单质量平面二点的 Fourier 乘子 $1/(2E_m)$ 也趋零。故此多项式消失，得到 (8)。

## 比较正测度

(8) 的同质量项在两粒子测度下的核是
$$
          (E_m(\mathbf q)-E_m(\mathbf p))
                                   \widehat\xi(-\mathbf p-\mathbf q)
$$
按所用 Fourier 号取相应反射。不同质量的这些向量彼此正交。将 (5) 用于任意非负紧支连续能量测试 $\varphi$ 及有限个质量 $S_0\subset S$，即
$$
 \sum_{m\in S_0}
      \int |\widehat\xi(\mathbf p+\mathbf q)|^2
          \frac{(E_p-E_q)^2}{4E_pE_q}
               \varphi(E_p+E_q)\frac{d^2\mathbf p\,d^2\mathbf q}{(2\pi)^4}
           \ \le\ \int\varphi(E)d\lambda_\xi(E).
$$
这里 $E_p=E_m(\mathbf p), E_q=E_m(\mathbf q)$。按[两粒子的相对能量](../contact/pair.md#两腿的相对能量)固定非零总动量作变量代换，每一项给出质量密度 $(1-4m^2/M^2)_+/(8\pi)$，包括 $m=0$。用切向窗使动量集中，再增大有限集合即可得 (3)。磁质量权在单粒子归一时消去。

最后在[法向公式](../frequency/mass.md#法向分量)中取 $t=(1+L)^{-1}$。$M\in[3/t,4/t]$ 上每个 $m\le L$ 的密度有数值正下界，故
$$
           c\,\#(S\cap[0,L])\le
                  t^4\lim_R R^4 C_J(\lceil tR\rceil)
                                \le Ht^{-\delta}.
$$
中间极限沿给出相应 $\rho$ 的进一步子列取得。这就证明了 (2)。
