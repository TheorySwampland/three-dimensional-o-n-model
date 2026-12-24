# 端点噪声的低频部分不需要截取大值

**研究推导，待复核。** 三维周期磁化率端点 $\beta_*$，$N\ge3$。采用[有底的大窗](../elliptic/forecast/start.md#允许磁窗在盒内有正的底)及[小写坐标](terminal.md#结论)。$n=R^3$，$x,y,w$ 为各带 $\sqrt2$ 的实轴再除以 $\sqrt{n g_R}$，$f$ 在小写坐标上计权。要求 $0\le f_j\le C/\sqrt n$，在报告盒 $D$ 与所需远壳上还满足 $f_j\ge c/\sqrt n$。在一访偏置的概率空间中再抽一枚端点，可把带一访分母的预测写成该端点处**报告噪声本身**的后验均值。

## 一个精确表示

写 $B_i=x_iw_i x_f w_f$，在 $\mu_i$ 下联合给出 $y$ 表和一枚位置 $J$，
$$
       \mathbb E_{\mu_i}\left[\phi(y)\mathbf1_{\{J=j\}}\right]
               = f_j\frac{\mathbb E[x_i w_i x_f w_j\phi(y)]}
                                  {\mathbb E B_i}.
$$
逐项非负性来自给定平面外坐标后的圆周图，求和给[一访偏置的边缘](visitnoise.md#结论)。取独立标准布朗运动 $W$，给出 $O(t)=t y_D+W(t)$，历史为 $\mathcal F_t$。对 $D$ 上任一确定正交投影 $P$，置
$$
         C^P_t=\mathbb E_{\mu_i}\left[
               \mathbf1_{\{J\in D\}}(P W(t))_J/f_J
                                      \mid\mathcal F_t\right].
$$
这是 $\mu_i$ 下的鞅，给定整个历史和只给 $O(t)$ 一样。按[带分母的原格点记号](score.md#结论)有
$$
               \boxed{\qquad
                 a_i(t)/\iota_i(t)=C^P_t+C^{I-P}_t .
                    \qquad}                                        \tag{1}
$$
确实两项和对任意光滑紧支 $\phi(O(t))$ 的积分，先在噪声上分部得到
$$
       \frac{t}{\mathbb E B_i}
          \sum_{j\in D}\mathbb E[x_iw_i x_f w_j\,\partial_j\phi(O(t))].
$$
由 $y,w$ 的一次共同旋转，这正是 $\mathbb E[x_i y_i x_f\phi(O(t))]/\mathbb E B_i$。恢复原格点单位时分子、分母同乘一个因子。由 Jensen 及鞅极大值估计，对于 $p\ge2$ 有
$$
       \boxed{\qquad
       \left\|\sup_{s\le t}|C^P_s|\right\|_{L^p(\mu_i)}
                    \le C\sqrt{p t}\,
                        \max_{j\in D}\frac{\sqrt{P_{jj}}}{f_j}.
             \qquad}                                                \tag{2}
$$
开头的精确表示及 (2) 只需要概率与有限磁窗，不用 W 或二荷纪录。若 $P$ 是第一批固定个数的有界宏观窗的正交投影，且每个标准化基向量都逐项为 $O(1/\sqrt n)$，则 (2) 对 $R$ 一致。特别
$$
           \mathbb E\big[\iota_i(t)(C^P_t)^2\big]
                \le C_P I_i^0\,t
$$
成立于**原报告律**。因左侧等于 $I_i^0\mathbb E_{\mu_i}(C^P_t)^2$，这正是带分母费用中对应的部分。

## 有限个方向的整程极限

以下假设 W，取[磁链子列](../saturation/newton/match.md)，$1<\rho<3/2$ 的可积二荷纪录。这里不需要 $R g_R$ 有正下界。记
$$
        u_j=\frac{\mathbb E[x_i w_i x_f w_j]}{\mathbb E B_i},
           \qquad A=\mathbb E[y_Dy_D^{\mathsf T}],
           \qquad c_t^P=(P u)^{\mathsf T}(I+t A)^{-1}O(t).
$$
取任意固定 $T$，$P$ 满足 $\max P_{jj}\le C/n$。则对任意固定 $1\le p<\infty$，
$$
       \boxed{\qquad
          \sup_{i\in D}\mathbb E_{\mu_i}
              \sup_{t\le T}|C^P_t-c_t^P|^p\longrightarrow0 .
                \qquad}                                             \tag{3}
$$
事实上 $P$ 的秩一致有界，作正交分解只须证明一根单位向量 $h$ 的情形，其中 $|h_j|\le C/\sqrt n$。记 $H(J)=h_J/f_J$，盒外取零。此时
$$
                 C^P_t=\mathbb E_{\mu_i}
                            [H(J)\, h\cdot W(t)\mid O(t)] .
$$
将 $H$ 乘到 $\mu_i$ 的报告律上，得到的有限带号测度与未偏置的匹配高斯报告律乘 $u\cdot h$ 在总变差下趋近。确实将 $h$ 拆正负部。每个非负方向的分子是把 $B_i$ 的两根端腿之一换掉，可由 $f,f+h_+,f+2h_+$ 的一访项线性组合得到，负部同样。按[根与磁窗允许重合的估计](score.md#端点密度的总变差)，这些一访报告在全部固定剂量下总变差趋近，无需该页后续的端点鞅步骤。$h$ 可随 $R$ 变化，只用有界系数，因为相应的带根矩核收敛在端点位置的张量二范数中成立。未归一化的一访质量与 $\mathbb E B_i$ 双向可比，且 $\|u\|_2$ 有界。

在 $T$ 时另给一次独立噪声的报告 $O'=y_D+\xi'$。两份报告相当于总精度 $T+1$，故上述带号比较对二者的联合律也成立。对任意模至多一的测试 $\psi(O(T))$，将读数
$$
                 h\cdot W(T)=h\cdot(O(T)-T y_D)
$$
换成 $h\cdot(O(T)-T O')$ 不改变它与 $H(J)\psi(O(T))$ 配对的积分。所换的读数在真实偏置律及匹配高斯律下都有任意固定高矩，直接用 $W(T)-T\xi'$。由总变差、截断及高斯回归得到
$$
      \mathbb E_{\mu_i}|C^P_T-c_T^P|=o(1),
$$
这里还用[一访边缘总变差](visitnoise.md#结论)将高斯下的线性预测配对换回真实偏置律。线性读数的高矩界也由带根固定阶比较得到。故由 (2) 可把末时逼近升至所有固定矩。沿整段时间，$c_t^P$ 的漂移为
$$
    (P u)^{\mathsf T}(I+t A)^{-1}
       \big(\mathbb E_{\mu_i}[y_D\mid O(t)]-A(I+t A)^{-1}O(t)\big).
$$
其时间积分的绝对值按[带号预测的线性项](score.md#余下的线性项)所用的独立报告论证，在全部固定阶矩下趋零。这里只依赖[一访对数似然与总变差](visitnoise.md)，不依赖未偏置横色的高通指数估计。减去此漂移再对鞅用极大值界即得 (3)。

## 与低频报告截断合用

若还取 $R g_R\ge c_0>0$，则[有限个块的限制](finite.md#结论)对本页大窗也成立。在该证明的输入中唯一额外的逐端点要求是端点向量的空间 $p>2$ 阶首值。现由
$$
        \big|\mathbb E[x_i w_i x_f w_j]\big|
            \lesssim \frac{b_R}{n g_R\sqrt n}\,
                       \left(\frac R{1+|i-j|_\infty}\right)^\rho
                 \qquad(j\in D)                                     \tag{4}
$$
给出。平移至 $i=0$，记 $H_{jk}$ 为[一远一近的三点 (3)](../twoplane/regular.md#结论)所用的二荷与两磁端读数，$d_j=(1+|j|_\infty)/R$。取 $a$ 为轴上离零固定倍 $R$ 的另一枚点，$G(a)\gtrsim g_R$。由该页末节的同号三角、普通轴值增长和对 $H_{ak}$、$H_{aj}$ 采用该页 (3)，
$$
          H_{jk}\le\frac{2G(j)H_{ak}+2G(k)H_{aj}}{G(a)}
                          \lesssim g_R b_R d_j^{-\rho}d_k^{-\rho}.
$$
这里全用原纪录，比 $R$ 大的固定倍率只需常数比较。若 $j$ 或 $k$ 等于零，相同估计也可用普通配对上界，因 $b_R R^\rho\gtrsim1$。对 $k$ 按磁窗求和，恢复小写坐标即得 (4)。

因此对[有限块投影](finite.md#结论)取 $P$，(3) 控制 $C^P$ **不限制报告大小**，同时[有限维的均方结论](finite.md#结论)在块平均报告有界处控制整个 $C^I$。后一项换成一访偏置律时可用 $\rho_t=\iota_i/I_i^0$ 在所限区域的任意预定阶矩，由 $\rho_t\le\|f\|_2^2\lambda_t$ 及该文的最大特征值估计。因而固定剂量区间内若带分母的均方误差没有趋零，必须有来自 $C^{I-P}$ 的残差落在低频观测大值处。这里没有假设高、低两部分在偏置后验中正交。
