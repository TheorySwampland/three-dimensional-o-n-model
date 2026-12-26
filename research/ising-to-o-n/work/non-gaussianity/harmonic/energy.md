# 极点尺度单桥的局部双访与横向二荷积分

**研究推导，待复核。** 固定有限 $N\ge4$。沿用[局部二荷的设定](local.md#大窗和局部尺度)，在三维最近邻零场铁磁单位球面模型的偶周期磁化率端点先取周期热力学极限，沿可积二荷纪录取格距极限。以下先不假设 W，取该文的磁窗 $f$，记 $g=g_R,b=b_R$。实场 $tM$ 满足
$$
                       t\ge0,\qquad t^2\tau\le L .
$$
这里 $\tau^2=1-\langle M^4\rangle_0/3$。以 $V_{ij}(t)$ 表带场横向二点，$K_{ij}(t)$ 表带场的横向二荷，二者用[平移单腿判别式](../duplicate/shift.md#只平移两处各一根腿)的单位。带场的指定 $f\to f$ 桥测度记作 $\mu^t$，质量 $V(t)(f,f)\le1$，$T_i$ 为其在 $i$ 的实际时间。写
$$
               l_{ij}(t)=\int T_i T_j\,d\mu^t .
$$

## 结论

任给 $\epsilon>0$，$1\le s\le R$。对边长至多固定倍 $s$ 的任一格盒 $I$，有
$$
 \boxed{\qquad
      \int\left(\frac{\sum_{i\in I}T_i}{s^3 B(s)}\right)^2 d\mu^t
                         \lesssim_{L,\epsilon} m_s^{-1+\epsilon},
       \qquad}                                                     \tag{1}
$$
其中 $B(s)=b(R/s)^\rho$，$1<\rho<3/2$ 为纪录指数，$m_s=D(s)^2/g$，$D$ 是[局部磁权](local.md#大窗和局部尺度)。特别地，在固定倍大盒内以 $\omega_i=R^{-3}$ 求和，
$$
      \boxed{\quad
         \sum_{ij}\omega_i\omega_j
                \frac{l_{ij}(t)}{b^2}\frac{V_{ij}(t)}g
                                      \lesssim_L 1 .
          \quad}                                                    \tag{2}
$$
在 [W 及主磁窗](../largefield/row.md#结论)下，结合[三腿转置和](../duplicate/trace.md)与[异常点对](../onset/exception.md)，在主窗格盒内即得
$$
      \boxed{\qquad
        \limsup_R\sup_{t^2\tau\le L}
               \sum_{ij}\omega_i\omega_j\,K_{ij}(t)/b^2<\infty .
             \qquad}                                                \tag{3}
$$
(2) 的求和密度在这段极点尺度内还一致可积，见末节。未对 (3) 中的二荷密度声称这一加强。

## 大于局部场强时的二次势

$t^2\le m_s$ 时 (1) 直接是[小盒双访 (11)](local.md#小盒方差的全部固定阶导数)。设 $t^2>m_s$。$m_s\gtrsim1$，故可将 $t$ 有上界的情形并入该引文。只须处理 $t\to\infty$。设场轴为第一轴，
$$
     v_i=\frac{\mathbf1_I(i)}{s^3 B(s)},\qquad
     Q=\sum_i v_i z_i^2,\qquad Q_\theta=\Re(e^{-2\mathrm i\theta}Q),
                  \qquad z_i=s_i^1+\mathrm i s_i^2 .
$$
任取固定的 $|\theta|\le\theta_0<\pi/8$。置
$$
    V_\theta(h)=\frac{\langle M^2 e^{h Q_\theta}\rangle_0}
                         {\langle e^{h Q_\theta}\rangle_0},\qquad
         A_\theta=\langle M^2 Q_\theta\rangle_0=A_0\cos(2\theta).
$$
由[局部矩与协方差 (10)](local.md#小盒方差的全部固定阶导数)，对任意固定整数 $n\ge2$，在与图、$s,t$ 无关的小复圆盘内，
$$
   |V_\theta(h)-1-h A_\theta|
                  \le C_{n,L} (m_s^{-1}|h|^2+|h|^{n+1}).           \tag{4}
$$
确实，分子减去分母的前 $n$ 阶系数都由 $C_n(\tau+m_s^{-1})\le C_{n,L}m_s^{-1}$ 控制。余项及分母用零场小指数矩和磁四阶界，取小圆盘使分母离零。

同时有真实带场均值的界
$$
       |\langle Q_\theta\rangle_t - t^2 A_\theta/2|
                 \lesssim t^3\tau m_s^{-1/2}
                 \lesssim_L t m_s^{-1/2}.                          \tag{5}
$$
具体地按[一访亲和度 (3)–(4)](../continuation/space/pole.md#一访的损失)，在零场指定桥上令 $R_t$ 为扣量后实源配分比与原实源配分比的商，$S=\sum v_i T_i$。则
$$
     0\le A_0-\frac{2\langle Q\rangle_t}{t^2}
          =\int S(1-R_t)d\mu^0
          \le 2\sqrt{\int S^2 d\mu^0}
                       \sqrt{\int(\sqrt{R_t}-1)^2d\mu^0}.
$$
第一根号由 (1) 的零场情形控制，第二根号至多 $t\tau/\sqrt2$。这里没有使用尚待控制的带场双访。

对小实 $h\ge0$，按 $e^{h Q_\theta}$ 倾斜的零场律有
$$
             \log\langle e^{tM}\rangle_{h,\theta}
                                     \le t^2 V_\theta(h)/2 .
$$
这是[小势的扇区 (3)–(4)](../blocktilt/pole.md#小势和根的扇区)。$hQ_\theta$ 写成常数减去相对旋转后主轴的非负横向二次型，故磁根参数落在 $|\arg c|\le2\theta_0<\pi/4$，对各因子有 $\log|1+c| \le\Re c$。原磁源由乘积公式有 $\log\langle e^{tM}\rangle_0\ge t^2/2-t^4\tau^2/8$。结合 (4)、(5)，
$$
  \log\langle e^{h(Q_\theta-\langle Q_\theta\rangle_t)}\rangle_t
       \lesssim_{n,L}1+ h t m_s^{-1/2}
                         +t^2(m_s^{-1} h^2+h^{n+1}).               \tag{6}
$$

给任意小的 $\delta>0$，取 $h=c m_s^{(1-\delta)/2}/t$ 和 $n$ 使 $\delta(n+1)\ge2$，$c>0$ 足够小。因 $m_s<t^2$，右侧有界。用中心化读数的正部、负部均值相等，在 $\theta=\pm\theta_0$ 两处取差得到
$$
              \|\Im Q\|_{1,t}\lesssim_{\delta,L}
                          t\,m_s^{-(1-\delta)/2},                  \tag{7}
$$
其中 $\theta_0>0$ 固定，$\langle\Im Q\rangle_t=0$。

## 用较小的实剂量补高矩

对所有固定 $p$，
$$
                 \|\Im Q\|_{p,t}\lesssim_{p,L}t .                 \tag{8}
$$
这里需要中心化以后的双向界。详细说明如何只用[小势下的正规性](../blocktilt/pole.md#复参数上的正规性)部分，免去磁窗与二荷的匹配要求。设
$$
  F(z,u)=\langle e^{\sqrt{2z}tM}\rangle_{u/t,\theta}
                   \exp[-z t^2 V_\theta(u/t)] .
$$
对 $0\le u\le1$，$\log F(1/2,u)\ge-C_L$ 由 (4)、(5) 和 $\langle e^{uQ_\theta/t}\rangle_t$ 的 Jensen 下界得到。如引文，关于 $z$ 作根乘积 $F(z,u)=\prod_j(1+c_jz)e^{-c_jz}$。上述正下界及 $\log|1+w|-\Re w\le-c_*\min(|w|,|w|^2)$，$|\arg w|\le2\theta_0$，给 $\sum|c_j|^2\le C_L$。因此 $|F(z,u)|\le e^{C_L|z|^2}$，对 $z^m$ 提取系数得 $\le(C_L/\sqrt m)^m$，$m\ge1$。

再在 $u$ 的复单位盘作延拓。对 $|u|\le c_1t$，零场小指数矩及磁次高斯界给 $|F(z,u)|\le C e^{C |z|t^2}$，故第 $m$ 个系数模至多 $(Ct^2/m)^m$。以此界在 $u$ 截断至 $2m$ 次，在单位盘的误差至多 $(C'/m)^m$，对充分大的 $t$ 一致。在 $[0,1]$ 上用 $2m+1$ 个等距点插值到单位盘，放大至多 $C^{2m}$ 倍。于是得到在 $u=\pm1$ 处 $|F(1/2,u)|\le C_L$。由 (4)、(5) 以及原磁源配分下界，
$$
      \langle e^{\pm(Q_\theta-\langle Q_\theta\rangle_t)/t}\rangle_t
                                      \le C_L .
$$
这证明 (8)。以上只用了零场的指数矩和磁源四阶亏损，不要求局部小窗在连续空间中预先固定。

由 (7)、(8) 插值，取足够小的 $\delta$ 和足够大的固定 $p$，得到
$$
           \langle(\Im Q)^2\rangle_t
                     \lesssim_{\epsilon,L} t^2 m_s^{-1+\epsilon}.
$$
[两次标记的恒等式](../larger/pair.md#有限图上按磁端接法分开)给
$$
     2\langle(\Im Q)^2\rangle_t
       =\sum_{ij} v_i v_j K_{ij}(t)+t^2\int S^2d\mu^t .
$$
保留第二项即得 (1)。

## 逐档能量

将 $1\vee |i-j|_\infty$ 放入二进距离档 $s$，超过 $R$ 的部分并入末档。以 $O((R/s)^3)$ 个边长固定倍 $s$ 的格盒覆盖每档的点对。由 (1) 在每个盒取总量和零场轴值上界，得到
$$
 \sum_{\text{档 }s}\omega_i\omega_j
           \frac{l_{ij}(t)}{b^2}\frac{V_{ij}(0)}g
       \lesssim_{L,\epsilon}
           (s/R)^{3-2\rho}m_s^\epsilon
       \lesssim_{L,\epsilon}(s/R)^{3-2\rho-\rho\epsilon}.           \tag{9}
$$
取足够小 $\epsilon$，总和一致有界。把 $t$ 和零调换位置也有同一结论。确实 (6) 在[上篇的零场形式](local.md#大窗和局部尺度)给 $l_{ij}(0)\lesssim B(s)^2/m_s$ 于此档。对每个覆盖盒 $I$，
$$
     \sum_{i,j\in I} V_{ij}(t)
            \lesssim_L \sum_{i,j\in I} V_{ij}(0)
            \lesssim s^6 g m_s .
$$
第一步用[非负测试二次型](strong.md#一张有限图上的比较)，第二步用 $D(l)^2\le(s/l)^{2\rho}D(s)^2$ 及 $2\rho<3$。

在 (9) 中，若要同时使用 $l(t)$ 和 $V(t)$，对桥作一次条件化。给定整条桥，用非负测试 $u_i=\omega_i T_i$ 在上述二次型比较中得 $V(t)(u,u)\lesssim_L V(0)(u,u)$。对 $\mu^t$ 积分，再用 (9)，这就证明 (2)。更一般地对这条桥上的任意非负权或筛选，所给的比较不变。没有对 $V_{ij}(t)$ 作逐点的增场比较。

## 横向二荷与已有资料

以下加上 W，使用主磁窗及[余图一访行](../largefield/row.md#结论)中的有限体积对角选择。在主窗格盒上 $\pi_i=f_i V(0)(i,f)\asymp R^{-3}$。除去[两臂小值的例外点对](../onset/exception.md#结论)，由[同号标记交错 (2)](../duplicate/shift.md#用原场的磁根控制系数)，$D_{ij}(t)\gtrsim g$。这里 $D_{ij}$ 为[两根同号臂](../duplicate/shift.md#只平移两处各一根腿)，与本页的 $D(s)$ 区分。故用[逐点优化 (1)](../duplicate/trace.md#平移量可随点对选取)得
$$
   \frac{K_{ij}(t)}{b^2}
       \lesssim_L \frac{l_{ij}(t)V_{ij}(t)}{g b^2}
                      +\frac{B_{i|j}(t)B_{j|i}(t)}{g b^2}.
$$
第一项按 (2)，第二项按[三腿转置和 (7)](../duplicate/trace.md)，均可求和。例外点对在原左端的总贡献趋零。此即 (3)，不要求排除纯接触磁子列。按实场着色，左边的场平均也等于抽出原场全部普通路后，在实际余表上的二荷期望再平均，故 (3) 给出余图上每个固定内支窗二荷二阶矩的紧性。

## 两次访问的带权误差

再令 $t^2\tau$ 在固定正紧区间，求和限于主窗内任一固定内支盒。在此区域有
$$
 \boxed{\qquad
 \sum_{ij}\omega_i\omega_j
       \frac{|l_{ij}(t)-l_{ij}(0)|V_{ij}(t)
                    +l_{ij}(0)|V_{ij}(t)-V_{ij}(0)|}{b^2 g}
                                 \longrightarrow0 .
       \qquad}                                                     \tag{10}
$$
确实，第一项把绝对值移入桥的积分，得到 $\int T_i T_j|R_t-1|d\mu^0$。这仍是非负向量的外积之和。因此在总积分中可按二次型把 $V(t)$ 换成常数倍 $V(0)$。在距离小于 $\delta R$ 处用 (9) 及零场同一式，其余处 $V(0)\lesssim_\delta g$。取一枚主窗内支的光滑非负速率覆盖求和区域，按[主窗先读一条新桥 (2)](../largefield/row.md#在主窗上先读一条新桥)，
$$
         \int\left(\sum_i\omega_i T_i/b\right)^2
                    |R_t-1|\,d\mu^0 \longrightarrow 0
$$
其中 $i$ 仍限于求和区域。先送格距再送 $\delta\downarrow0$ 即得第一项。第二项在近处改用 (9) 中调换 $t$ 与零的版本，其余处 $l_{ij}(0)\lesssim_\delta b^2$，用[横向核的平方差 (7)](strong.md#两次正分解)即得。这里的结论在 $t^2\tau$ 的正紧区间上统一，亦可对违反者沿更小子列取到严格正的剂量极限。

零场乘积密度由 (9) 及正距处一致有界而一致可积，故 (10) 给出 $l_{ij}(t)V_{ij}(t)/(b^2 g)$ 关于 $\omega\otimes\omega$ 的一致可积性。该结论尚未把 $l_{ij}(t)/b^2$ 本身提升到平方一致可积。

## 余图端点密度的全分量速度

作为 (3) 的推论，用[余图端点对](../overlap/density.md#结论及压力推论)的 $\mathcal B_s,\gamma,\kappa$，$s=t^2\tau$ 在固定正紧区间 $J$ 中，对全部固定有限 $N\ge3$ 有
$$
       \limsup_R\sup_{s\in J}
         \mathbb E_{\mathcal B_s}\gamma\{\kappa>M\}\le C_J M^{-1/3}
                         \qquad(M\ge1).
$$
$N=3$ 用所引原文。其余分量取速率 $\mathbf1_{RD}/(R^3 b)$，$D$ 为主磁窗的开立方体。给定旧桥，另抽一条普通桥，其在此速率的总时间记为 $L_D$。余图在同一速率的二荷二阶矩记为 $K_a(D)$。读一张正交于场轴的颜色平面并平均所有旧桥，按 (3) 得 $\mathbb E_{\mathcal B_s}K_a(D)\lesssim_J1$。

对短时间，用 $0\le w\le1$ 的光滑内支速率窗从下逼近。按[内支钟的短时间估计](../largefield/append.md#端点落在小集合上的概率)，记 $F$ 为主窗的连续极限，$F_1$ 为其任一内支截断，取 $w=1$ 于该截断支撑。对 $\lambda\ge1$，
$$
  \limsup_R\sup_{s\in J}\mathbb E_{\mathcal B_s}
       \widehat\mu_a\{L_D\le1/\lambda\}
    \le 2e\|G\|_{\rm op}\|F-F_1\|_2^2+
                     2e(\alpha\lambda)^{-1}\|F_1\|_2^2 .
$$
固定 $\lambda$ 后放开截断，右端为 $O(1/\lambda)$。最后将[时间加权的矩阵界 (2)](../overlap/density.md#任意有限图的一访问法)用于整盒指标钟，按[恢复未加权点对](../overlap/density.md#恢复未加权的端点对)取 $\lambda=M^{1/3}$ 即得。下逼近只在短时间估计中使用，二荷矩使用同一整盒指标钟，故常数不随截断变化。
