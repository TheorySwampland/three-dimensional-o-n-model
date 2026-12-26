# 单侧曲率下的低谱零能方程

**条件定理，研究推导待复核。** 取[正振子谱底](oscillator.md)的三维临界自由 XY、W。记
$$
       H_*=\mathsf M^2/4,\qquad Q_*=R^2,\qquad K_*=H_*+Q_*,
                  \qquad R=\widehat R .
$$
在去掉 $p,Y$ 的重数空间上用内积第二槽线性。假设有 $h>0$，对 $\operatorname{Dom}H_*^2$ 中所有 $R$ 谱支撑有界的向量 $\zeta$ 都有
$$
  \boxed{\qquad
       Q_*[H_*\zeta]-\Re\langle H_*^2\zeta,Q_*\zeta\rangle
                                  \ \ge\ h H_*[\zeta].
       \qquad}                                                      \tag{1}
$$
下面只使用这一侧的界，不预设角算子笔的一次项有自伴实现，也不要求反向二阶差的上界。

## 结论

任取 $0<\lambda<\min(h,1)$，$P=\mathbf1_{[0,\lambda]}(K_*)$。则对 $\eta=P\eta$，$0\le s<1$ 有
$$
 \boxed{\begin{aligned}
             \|e^{s Q_*}\eta\|^2
                 &\le\left(\frac{1+s}{1-s}\right)^\lambda\|\eta\|^2,\\
             H_*[e^{s Q_*}\eta]
                 &\le\frac{1-s^2}{4(sh-\lambda)}
                    \left(\frac{1+s}{1-s}\right)^\lambda\|\eta\|^2
                        \qquad(sh>\lambda).
 \end{aligned}}                                                      \tag{2}
$$
故 $f_\eta=e^{Q_*}\eta$ 在每一有限半径段属于 $H_*$ 的局部形式域，且
$$
                    H_*(\psi,f_\eta)=0                               \tag{3}
$$
对每个 $R$ 支撑有界的形式测试 $\psi$ 成立。测试可触及 $R=0$。这里局部配对是在测试支撑邻域给另一槽作光滑紧支截断，不要求 $f_\eta$ 在整个空间平方可积。

## 半径截断的基本式

以下推导中简写 $H=H_*,Q=Q_*,K=K_*$。写 $E=\operatorname{Dom}\sqrt H$，$V=E\cap\operatorname{Dom}R$，均用图范数。由[质量传播和径向相位](../modular/pencil.md#局部相位的精确系数)，光滑实函数 $g(R)$ 在无穷端恒定时有
$$
               H[g\xi]-\Re H(\xi,g^2\xi)=\tfrac14\|g'\xi\|^2
                                                                    \tag{4}
$$
只用 $g'(0)=0$ 的情形。事实上二次系数在正半径是 $(g')^2/4$。在零端以同一函数在 $[0,\epsilon]$ 上的 Lipschitz 常数作上界，令 $\epsilon\to0$ 得零，见[加权后的一步](drift.md#加权后的一步)对零端的处理。此处只引用质量传播给出的计算，与该文另设的伸缩无关。

$V$ 中有界半径测试稠密，见[径向截断](../weakform/curvature.md#把下界用在整条平移轨道上)，也可对递增的光滑截断用 (4) 及图弱收敛后取凸组合。在有界半径测试上记
$$
             L(\xi,\eta)=i\{H(Q\xi,\eta)-H(\xi,Q\eta)\}.
$$
这是 $H[e^{-itQ}\xi]$ 的一次项，二次项为 $Q[\xi]$，按 (4) 取 $g=Q$ 在支撑邻域的光滑截断并用二重交换子。由非负性 $|L[\xi]|\le2\sqrt{H[\xi]Q[\xi]}$，故 $L$ 延拓为 $V$ 上的连续 Hermitian 形式。配对的两槽如有严格正的半径间隙，$H$ 和 $L$ 都为零，先对紧支槽按[紧支形式的局域性](../atlas/pencil.md#紧支测试与局域性)计算，再逼近。若第一槽有界半径，第二槽只在 $E$ 亦可局部计算。

## 得到指数权

取光滑实截断 $q_n(R)$，$0\le q_n\le R^2$，在 $R\le n$ 为 $R^2$，在无穷端恒定，$0\le q_n'\le 2R$。取 $\eta=P\eta,\ \|\eta\|=1$，$w=e^{s q_n}\eta$。用 (4)，
$$
 H[w]+(1-s^2)\|Rw\|^2
       \le\Re\langle w,e^{s q_n}K\eta\rangle
       \le\lambda\,N_n(s),
       \qquad N_n(s)=\|e^{s q_n}P\|^2 .
$$
因为 $\frac d{ds}\|w\|^2\le2\|Rw\|^2$，先积分再对单位 $\eta$ 取上确界，得到
$$
       N_n(s)\le 1+\int_0^s\frac{2\lambda N_n(a)}{1-a^2}\,da
                  \le\left(\frac{1+s}{1-s}\right)^\lambda=:N(s).
$$
若 $P=0$ 以下结论平凡。令 $n\to\infty$，用谱定理及形式下半连续性即得 (2) 第一行和 $H[e^{sQ}\eta]\le\lambda N(s)$。每个固定 $s<1$ 还可先在某个 $s'>s$ 使用第一行，故 $Q e^{sQ}P$ 有界。

写 $f=e^{sQ}\eta,\ g=e^{sQ}K\eta$。如[时变权 (4)](bottom.md#把热乘积中的权改为双曲正切)，仅用两槽上半径相位的二次式作解析延拓，即有
$$
 H(\xi,f)+(1-s^2)\langle\xi,Q f\rangle-is L(\xi,f)
                                 =\langle\xi,g\rangle
                          \qquad(\xi\in V).                          \tag{5}
$$
具体地对有界半径 $\xi$，在该文公式取测试 $e^{sQ}\xi$、右槽 $f$。左端的 $K$ 配对变成 $\langle e^{sQ}\xi,K\eta\rangle$。用 $V$ 连续性延拓。这里没有使用该文的热乘积极限。

## 用预解式保留曲率符号

先把 (1) 写作
$$
                 \Re\{-iL(Hu,u)\}\ge h H[u]                          \tag{6}
$$
于 $u\in\operatorname{Dom}H$ 且 $u,Hu\in V$。在原来有界半径及 $\operatorname{Dom}H^2$ 的测试上由 $L$ 的定义得到，$Hu$ 仍支在原段，由[余弦的有限传播](../modular/pencil.md#局部相位的精确系数)对差商即见。下述逼近给一般情形。

由速度 $1/2$ 的有限传播，$\|[R,\cos(t\sqrt H)]\|\le C |t|$。将 $R$ 谱分成宽 $|t|$ 的相邻区间，余弦矩阵只余固定多条带，在每条上先将 $R$ 换成各段的左端点，支付两份 $|t|$ 误差即可。可先对 $R$ 的有界截断作，再按闭性得到定义域保持及该界。因此对实偶 Schwartz 函数 $F$，其 Fourier 变换紧支且 $F(0)=1$，$F(\epsilon\sqrt H)$ 在 $R$ 图范数中强趋恒等，且在 $H$ 的图范数中同样。对 $u$ 及 $Hu$ 分别使用，得所需 $V$ 范数收敛。再将固定 $\epsilon$ 的向量换成
$$
                       F(\epsilon\sqrt H)\mathbf1_{R\le n}u .
$$
$F(\epsilon\sqrt H)$ 和 $H F(\epsilon\sqrt H)$ 都从原空间有界地映入 $E$，在 $R$ 图域也有界，由相同的余弦估计即得。所以此逼近同时给 $u,Hu$ 的 $V$ 收敛，且向量有有界半径支撑及任意阶 $H$ 矩。这证明 (6)。

现在对 $\epsilon>0$ 取 $u=(1+\epsilon H)^{-1} f$。由
$$
              (1+\epsilon H)^{-1}
                     =\int_0^\infty e^{-t}
                                \cos(t\sqrt{\epsilon H})\,dt
$$
及上述交换子界，预解式保持 $R$ 图域。故 $u,Hu=(f-u)/\epsilon$ 属于 $V$。在 (5) 取 $\xi=Hu$。因 $L(Hu,Hu)$ 为实，
$$
         \Re\{-iL(Hu,f)\}=\Re\{-iL(Hu,u)\}\ge h H[u] .
$$
又 $H(Hu,f)=\|Hu\|^2+\epsilon H[Hu]$，故
$$
        \|Hu\|^2+(1-s^2)\Re\langle Hu,Q f\rangle
                        +s h H[u]\le \Re\langle Hu,g\rangle .
$$
固定 $s<1$，这先给 $\|Hu\|$ 的一致上界，于是 $f\in\operatorname{Dom}H$。再令 $\epsilon\downarrow0$，
$$
            (1-s^2)\Re\langle Hf,Q f\rangle
                     +s h H[f]\le \Re\langle Hf,g\rangle .
$$
这里 $\Re\langle Hf,Q f\rangle\ge-\|f\|^2/4$，可在 (4) 用 $g_n(R)$ 为 $R$ 在两端的光滑有界逼近，导数在 $[0,1]$，原点邻域为常数，逐点趋于 $R$ 且 $0\le g_n\le R$。因 $Q f$ 有限可取极限。

## 逆向使用有界谱带

让 $\eta(t)=e^{tK}P\eta,\ f(t)=e^{sQ}\eta(t)$，固定 $s<1$。上节已得 $e^{sQ}P$ 为到 $H$ 算子域的有界映射，因此 $f(t)$ 在此域内可微，导数即 (5) 中的 $g$。于是
$$
       \tfrac12\frac d{dt}H[f(t)]
              \ \ge\ s h H[f(t)]-\tfrac14(1-s^2)\|f(t)\|^2 .
$$
乘 $e^{-2sht}$ 从零积分到无穷。$sh>\lambda$ 时由前面的 $H[f(t)]\le\lambda N(s)e^{2\lambda t}\|\eta\|^2$，无穷端项消失。又 $\|f(t)\|^2\le N(s)e^{2\lambda t}\|\eta\|^2$，得 (2) 第二行。因 $\lambda<1$，右侧趋于零。对任意有界半径测试 $\psi$，先用 Cauchy 及此界，再在测试支撑邻域截断 $e^{sQ}\eta$ 并令 $s\uparrow1$。闭形式对有共同紧支、光滑一致收敛的半径乘子连续，按[径向相位界](../modular/pencil.md#局部相位的精确系数)作 Fourier 积分即可。由此得 (3)。
