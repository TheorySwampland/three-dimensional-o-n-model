# 时间加倍时两张切面的似然与能量差

研究推导，待复核。取[固定截面](shape.md)的三维最近邻单位球面铁磁，$N\ge2$ 固定，零场。$L$ 为二次幂，横截面积 $B=L^2$，短周期 $2t=rL$，体积 $V=2t B$，长周期 $n=4t$。先固定整数 $r\ge1$。在时间 $j,j+1$ 之间记[高斯观测](plane.md)为
$$
             z_{j,i}=\beta(s_{j,i}+s_{j+1,i})+\sqrt\beta\,g_{j,i},
$$
其中 $g$ 逐点独立且为标准 $N$ 维高斯。取 $z=z_0$，$w_\pm=z_{\pm t}$。短周期中 $w_+=w_-=w$。记 $(z,w_+)$ 的短、长周期律为 $p,q$，似然比为 $D=dq/dp$。下文不把 $D$ 与配分的对数超额 $D_{L,r}$ 混用。

## 结论

置 $R_i(z,w)=\mathbb E_p(s_{1,i}\mid z,w)$，$U_1$ 为第 1 层内全部水平键的点积和。条件期望按原始自旋及观测的联合律读取。令
$$
 \begin{aligned}
     E(z,w)&=B^{-1}\left[\sum_i|R_i(z,w)|^2+
                                  \mathbb E_p(U_1\mid z,w)\right],\\
     \Delta R_i&=R_i(z,w_+)-R_i(z,w_-),\qquad
     P=\frac1{2B}\mathbb E_{\rm long}\sum_i|\Delta R_i|^2 .
 \end{aligned}
$$
有每点能量差的有限图恒等式
$$
       \boxed{\quad e_{L,r}-e_{L,2r}=P-\operatorname{Cov}_p(D,E).\quad} \tag{1}
$$
短到长的记录重权是唯一可能的负项。在任一有序点，沿二次幂 $L$，
$$
 \boxed{\begin{aligned}
    \lim_L\mathbb E_pD^2
       &=(4/3)^d\exp\{d(B_r+B_{3r}-2B_{2r})\},\\
    \liminf_L V P
       &\ge(N-1)\left[\frac A4\sum_{k\in\mathbb Z^2}
                      \frac{2\pi r|k|}{\sinh(2\pi r|k|)}
               +\frac{(\rho-\beta m^2)^2}
                   {\rho[N\beta+2\beta^2(1+a-2m^2)]}\right].
 \end{aligned}}                                                       \tag{2}
$$
沿用 $A=m^2/\rho$、$d=(N-1)/2$、$B_r$ 的[压强记号](shape.md)，$a$ 为体最近邻点积，零频的比取一。更有以下结论。

* 只读两张观测的平均差，已可把 $D$ 的二阶均方误差压至 $O_N(e^{-2\pi r})$。再读任意给定有限组低频，余量有精确公式，穷竭频率后为零，见 (6)。
* 若某有序分支有有限右端，从内部一点 $\alpha$ 到 $\gamma$，$\gamma$ 从内侧趋向右端，则
$$
        \lim_{\gamma\uparrow\text{右端}}\liminf_L
                 \int_\alpha^\gamma V\operatorname{Cov}_p(D,E)\,d\beta
                                              =+\infty .              \tag{3}
$$
    这由 (1)、$P\ge0$ 及[只加倍时间的端点式 (2)](shape.md#结论)给出。对 $P$ 还可在任意内部区间用 Fatou 代入 (2)。下文逼近 $D$ 的误差未乘 $V$，还不足以在 (3) 中直接将 $D$ 换成低频似然。

## 两张观测的配分

令 $F(z,w)$ 为观测间 $t$ 层的配分核，内部竖键与全部水平键按真实权重，第一及末层分别加 $z\cdot s_1,w\cdot s_t$，再乘 $e^{-\beta B}$。积分基准为每张观测上独立的协方差 $\beta I$ 的中心高斯 $\nu$。因
$$
         e^{\beta s\cdot u}
            = e^{-\beta}\int e^{z\cdot(s+u)}\,d\gamma_\beta(z)
$$
且 $F$ 对称，偶数次核乘积的迹 $\operatorname{Tr} F^{2j}=Z_{L,jr}$。于是
$$
     p(dz\,dw)=\frac{F(z,w)^2}{Z_{L,r}}\,d\nu(z)d\nu(w),
       \qquad q(dz\,dw)=\frac{F(z,w)F^3(z,w)}{Z_{L,2r}}\,d\nu(z)d\nu(w).
$$
这里 $F^3$ 为核乘积。特别地
$$
                 \mathbb E_p D^2=\frac{Z_{L,r} Z_{L,3r}}{Z_{L,2r}^2}.
$$
[长宽比展开 (1)](shape.md#结论)即给 (2) 首式。短周期给定两张观测后，两侧独立，跨面点积的条件均值为 $|R_i(z,w)|^2$。长周期给定三张观测后，跨面点积的条件均值为 $R_i(z,w_+)\cdot R_i(z,w_-)$，而第 1 层的内部水平能量仍只看 $(z,w_+)$。展开平方差，长周期两对边缘相同，即得 (1)。

## 低频联合律

对横截面取实正交 Fourier 基，内积用每点平均。从每对非零 $\pm k$ 中取一个代表，用 $\sqrt2\cos(2\pi k\cdot i/L)$、$\sqrt2\sin(2\pi k\cdot i/L)$ 两个实模式，仍用 $k,-k$ 分别编号。加上常数模式。只讨论固定的有限组，$L$ 充分大时没有混叠。用上标 $k$ 表示相应系数，零频也写上划线。定义
$$
      X=\sqrt{\frac Bt}\frac{\bar w-\bar z}{2\beta},
       \qquad (x_k,y_k)=\sqrt{\frac BL}\frac{(z^k,w^k)}{2\beta},
                                     \quad k\ne0 .
$$
短周期取 $s=r$，长周期取 $s=2r$。设 $u$ 为均匀球面方向。极限中 $\bar z/(2\beta),\bar w/(2\beta)$ 均为 $m u$，给定 $u$ 后，$X$ 和各 $(x_k,y_k)$ 组间独立，均为 $u^\perp$ 内的中心高斯，每个切向坐标独立同律。

* $X$ 的单坐标方差为 $A(1-r/(2s))$。
* $(x_k,y_k)$ 的单个切向坐标对，其方差为 $A G_{s,\omega}(0)$，协方差为 $A G_{s,\omega}(r/2)$，其中 $\omega=2\pi|k|$，
$$
      G_{s,\omega}(v)
        =\frac1s\sum_{j\in\mathbb Z}
               \frac{e^{2\pi\mathrm i jv/s}}{(2\pi j/s)^2+\omega^2}
        =\frac{\cosh(\omega(s/2-v))}{2\omega\sinh(\omega s/2)}
                                      \qquad (0\le v\le s).
                                                                      \tag{4}
$$

这些收敛包括任一固定阶矩，也适用于任意固定个相对时间位置。说明从[两层平均差](../thermal/layer.md#层平均差的二阶量)到本式的步骤。在 $h=L^{-2-\delta}$ 定向 $u$。每个非零三维模式用 $1/(L\sqrt{s L^3})$ 乘原始自旋 Fourier 和。由[横纵谱 (3)](shape.md#固定长宽比的场估计)，极限协方差在切向为 $A/[(2\pi j/s)^2+\omega^2]$，纵向为零。任意 $l\ge3$ 阶联合累积量由同一锥管圆盘估计至多
$$
          C_{l,s}\frac{s L^3 h^{1-l}}{(L\sqrt{sL^3})^l}
               \le C_{l,s} L^{1-l/2+(l-1)\delta}=o(1).
$$
取时间逆变换，每个横频模式的高时间频率尾由非零频高斯支配在任意固定阶范数至多付 $C_{p,s}(\sum_{j>J}j^{-2})^{1/2}$。式 (4) 的最后等号可由在圆上解 $-\partial_v^2+\omega^2$ 的 Green 方程得到。常数横频只取层差，三维零频消失，对时间比例 $0\le v\le1$，层差在 $\sqrt{B/(sL)}$ 归一化下的单切向方差为 $A v(1-v)$。

对定向场的方向平均再撤场，按[零场的总变差比较](../thermal/winding.md#回到严格零场)只需 $b$ 的二阶中心化范数 $O_s(L^{-1})$ 和均值离零，由[模长估计](shape.md#固定长宽比的场估计)给出。具体说，方向平均后只剩模长重权，$H=h sL^3$ 上对数密度导数是中心化的单方向均值，在整个撤场段的一阶范数至多 $C_s/L$，用 $\mu b=m^2+O_s(L^{-1})$ 后在 $b$ 离零处取 Lipschitz 界，其余用二阶尾即可。积分代价 $O_s(L^{-\delta})$。零场的同阶矩界仍由非零频高斯支配。最后在有界横频上，相邻层差乘 $\sqrt{B/L}$ 的二阶范数为 $O(L^{-1/2})$，由位移高斯界或逆变换直接求和得到，观测噪声同阶。故相邻层的平均和附带噪声都不改变极限。

## 完整似然的二阶逼近

只读平均差时取
$$
                   D_0(X)=(2/3)^d\exp(|X|^2/(3A)).
$$
这是 (4) 前给出的两个切向高斯律之比。其在短周期极限律下的二阶矩为 $(4/3)^d$。对 $k\ne0$，令 $D_k(x_k,y_k)$ 为 (4) 中长周期高斯对相对于短周期高斯对的密度比，切向各坐标取积。具体地，写 $\Sigma_s$ 为上面单坐标对的 $2\times2$ 协方差矩阵，$G$ 为两个输入向量的 Gram 矩阵，取
$$
        D_k=(\det\Sigma_r/\det\Sigma_{2r})^d
                \exp\!\left[\tfrac12
                   \operatorname{Tr}\{(\Sigma_r^{-1}-\Sigma_{2r}^{-1})G\}\right].
$$
该表达式在有限图上也有定义，不必选取切向标架。

令 $K_\tau$ 为以 $N(0,A/(2\omega))$ 为平稳律、单步相关 $e^{-\omega\tau}$ 的一维高斯转移核，密度相对于平稳律读取。核绕时间周期 $s$ 在两个时刻 $0,r/2$ 的联合律正是 (4)，这由相乘 $K_{r/2}K_{s-r/2}$ 的两个密度并归一化可验。积分对角密度有 $\operatorname{Tr} K_\tau=(1-e^{-\omega\tau})^{-1}$。与 $F$ 的核计算相同，单个切向坐标的似然二阶矩为
$$
            b_k=\frac{(1-e^{-2r\omega})^2}
                         {(1-e^{-r\omega})(1-e^{-3r\omega})}.         \tag{5}
$$
因此 $D_k$ 的二阶矩为 $b_k^{N-1}$。

取 $M\ge0$，$D^{(M)}=D_0\prod_{0<|k|\le M}D_k$。所有模式的极限比只读各自的内积，故对方向平均后仍是联合律的真实比。有
$$
 \boxed{\quad
      \lim_{T\to\infty}\lim_{L\to\infty}
             \mathbb E_p |D-\min(T,D^{(M)})|^2
          =(4/3)^d\left[
             e^{d(B_r+B_{3r}-2B_{2r})}
                            -\prod_{0<|k|\le M} b_k^{N-1}
                     \right].
      \quad}                                                         \tag{6}
$$
确实平方展开的交叉项在有限图上换成 $q$ 下的均值，截断后由联合弱收敛分别取极限，继而在极限高斯律下以二阶矩去截断。由 (5)，括号中的无穷乘积恰为前项，故再送 $M\to\infty$ 得零。取 $M=0$ 时即得均值差的误差估计。没有对有限图去掉截断后的指数矩作假设。

## 预测差的低频部分

以下期望取长周期。记 $C_j^k=\mathbb E(s_0^k\cdot s_j^k)$、$b_k'=w_+^k-w_-^k$。因为 $\Delta R$ 是给定三张观测后 $s_1-s_0$ 的条件均值，逐层展开有
$$
       \mathbb E[(\Delta R)^k\cdot b_k']
                  =2\beta(C_{t-1}^k-C_{t+1}^k).
$$
对每个固定 $k$，置 $c=(N-1)A$、$\omega=2\pi|k|$。有
$$
 \begin{aligned}
       B(C_{t-1}^k-C_{t+1}^k)&\longrightarrow
                                  \frac{c}{2\cosh(\omega r/2)},\\
       (B/L)\mathbb E|b_k'|^2&\longrightarrow
                             4\beta^2 c\,\frac{\tanh(\omega r/2)}{\omega}.
 \end{aligned}                                                       \tag{7}
$$
零频取连续值。第二式是 (4) 在对置时间的差。首式需要一阶差分。转移半正定给 $C_j^k$ 关于 $j$ 离散凸，因展开为非负权乘 $\lambda_a^j\lambda_b^{n-j}$ 之和。故 $(B/L)(C_0^k-C_{\lfloor vL\rfloor}^k)$ 经线性插值为凹函数，在 $0<v<2r$ 上由 (4) 收敛到 $c[G_{2r,\omega}(0)-G_{2r,\omega}(v)]$，零频为 $c v(1-v/(2r))/2$。在可微点 $v=r/2$ 以左右固定弦斜率夹住网格斜率，再令弦长趋零，即得第一式。

按 Parseval，$V P=(V/2)\sum_k\mathbb E|(\Delta R)^k|^2$。以 $b_k'$ 作投影并用 (7)，每个固定 $k$ 给下极限至少 $c\,r\omega/[4\sinh(r\omega)]$。对任意有限组可同时保留。

## 其余频率上的角流

写 $b'=b_0'$，$v=(\bar w_++\bar w_-)/(4\beta)$，取 $T$ 遍历内部坐标平面上的单位转动生成元。定义反对称矩阵
$$
       J=\sum_T ((T v)\cdot b')T=b'v^{\mathsf T}-v(b')^{\mathsf T}.
$$
它只读远处的两张观测。近面角流给
$$
        \mathbb E\sum_i(J z_i)\cdot\Delta R_i
                    =\sum_T\frac1{2\beta}
                     \mathbb E[(T\bar w_-)\cdot(T\bar w_+)]
                    \longrightarrow 2\beta(N-1)m^2 .               \tag{8}
$$
具体地，先把 $\Delta R$ 换为 $s_1-s_0$，积分近面噪声，左边为 $\sum_T2\beta\mathbb E[j_0^T((Tv)\cdot b')]$，$j_a^T=\sum_i(Ts_{a,i})\cdot s_{a+1,i}$。因 $(Tv)\cdot b'=(T\bar w_-)\cdot\bar w_+/(2\beta)$，将第 $1$ 至 $2t$ 层连同内部观测共同转动，作用导数为 $\beta(j_{2t}^T-j_0^T)$。平移 $2t$ 交换两张远面，$j_{2t}^T$ 与该测试的乘积均值等于 $j_0^T$ 那一项的相反数。故转动分部给 (8)。

沿 $VP$ 下极限子列可假定 $VP$ 有界。令 $H$ 是横频 $|k|\le M$ 的投影，$M$ 固定。由上述低频极限，
$$
              J\bar z=2\beta m^2 b'+o_{L^2}(L^{-1/2}),
         \qquad J z^k=O_{L^2}(L^{-1})\quad (0<|k|\le M).
$$
第一式用 $v\to m u$，$\bar z\to2\beta m u$ 以及 $L^{1/2}b'$ 的极限垂直于 $u$。因各 $(\Delta R)^k$ 的二阶范数为 $O(L^{-3/2})$，上述误差乘 $B$ 后仍给 $o(1)$ 的混合项。由 (7)，
$$
        \mathbb E\sum_i(J (Hz)_i)\cdot\Delta R_i
                    = 2\beta m^2 B\,\mathbb E[b'\cdot(\Delta R)^0]+o(1)
                    \longrightarrow 2\beta^2m^2 c .
$$

记 $D_*=N\beta+2\beta^2(1+a-2m^2)$。同[切面高频均方 (6)](plane.md#两类角速度)，$B^{-1}\|(I-H)z\|^2\to D_*$ 于二阶范数。该处需要定向纯态的水平混合以及点积在各方向的共同均值，固定长宽比下的周期极限保持相同，删去有限个非零低频只多 $o(1)$。因为 $\|J\|_{\rm op}\le |v||b'|$，由 (7) 及一致矩界
$$
          \limsup_L n^{-1}\mathbb E\|J(I-H)z\|^2
                                           \le \beta^2m^2 c D_* .
$$
从 (8) 扣除低频项再用 Cauchy，得到
$$
       \liminf_L\frac n4\mathbb E\|(I-H)\Delta R\|^2
                    \ge\frac{(N-1)(\rho-\beta m^2)^2}{\rho D_*}.
$$
因 $VP=(n/4)\mathbb E\|\Delta R\|^2$，加上已保留的有限各频率贡献，最后送 $M\to\infty$，得 (2) 末式。
