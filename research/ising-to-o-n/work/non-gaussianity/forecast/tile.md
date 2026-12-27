# 横向比较在真实格点上的尺度范围

**研究推导，待复核。** 接[两次横向报告](four.md#结论)，使用[真实报告的幂次精度](../harmonic/power.md#结论)。三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点先取该温度周期热力学极限、W 以及 $3/2<\rho<2$ 的宽二荷纪录。这里的四阶式均用当前格距的原图值，不先取四阶型极限。

## 结论

在固定闭立方盒 $D$ 的 $R$ 倍格点上取[主窗单位](spaced.md#结论) $Y,K,v,\eta$。置 $n=R^3$，$\mu$ 给每点质量 $1/n$，以 $f$ 表标量窗密度，实际列为 $f/\sqrt n$。以 $S_R(f,g;h,k)$ 写[正交四阶型](../summable/average.md#两对变量的正性)在这四列上的值，$d_R(f)=S_R(f,f;f,f)$，**不除** $\eta^4$。$K$ 作用在列或密度上都用原矩阵乘法。

取非负非零光滑函数 $a$，内支于 $D$，采样成密度。对 $0\le b\le1$，取
$$
                 p=\|K b\|_\infty,\qquad
                 P=\max(p,\eta^\epsilon).
$$
存在 $\epsilon,c>0$ 和 $C<\infty$，对允许逐格选择的 $b$ 一致有
$$
 \boxed{\begin{aligned}
   0\le S_R(a,a;a,b)&\le C\eta^4\int b\,d\mu,\\
   0\le S_R(a,a;b,b)&\le C\eta^4\left(P\int b\,d\mu+P^2\eta^c\right),\\
   0\le d_R(b)&\le C\eta^4\left(P^3\int b\,d\mu+P^4\eta^c\right).
 \end{aligned}}                                                     \tag{1}
$$
常数依赖所选的 $a$。可先将 $\epsilon$ 按需缩小，保持一个与该缩小无关的 $c$。$b$ 可到盒界。

## 把单腿的格差移到光滑窗

令 $S_R(a,a;a,b)=\int u_R b\,d\mu$，则 $u_R\ge0$。设 $D_j$ 表沿第 $j$ 个坐标的前向一步格差。对每个固定多重指标 $\alpha$ 有
$$
          \sum_{x\in RD} n^{-1}|D^\alpha u_R(x)|
                                      \lesssim_\alpha R^{-|\alpha|}\eta^4 .
                                                                    \tag{2}
$$
在取差分时先允许被测点走出大盒。由原场平移不变性，最后一条腿的一步平移可换成前三条腿同时反向平移。用那里格差的乘积公式，得到总计 $|\alpha|$ 阶差分分配到三根平移后的 $a$，支撑仍在大盒。每份的逐点界之积至多 $C_\alpha R^{-|\alpha|}$。测试最后一腿取任意模至多一的窗，由[有号窗的四阶上界](../summable/average.md#两对变量的正性)及 $v_i\asymp n^{-1/2}$ 得 (2)。这里用到绝对值后的一次积分。

每个坐标的一维格区间上，最大模至多绝对值的平均加一阶差分的绝对和。逐坐标使用三次，得到
$$
               \|u_R\|_\infty
                    \lesssim\sum_{\alpha\in\{0,1\}^3}
                           R^{|\alpha|}\int |D^\alpha u_R|\,d\mu
                    \lesssim\eta^4 .
$$
证明 (1) 首行。将 $u_R$ 换成其任意固定阶格差，右端再获得该阶的 $R^{-1}$ 因子。

## 让精度随窗口增长

由普通轴值的固定倍数比较，$\inf K a\ge c_a>0$，且 $\sup K a$ 有界。取 $u=c_a b/P$，则 $Ku\le Ka$，$\|u\|_\infty\lesssim \eta^{-\epsilon}$。按[同一精度的两种起点](four.md#同一精度的两种起点)，在第二根轴上放实高斯报告，精度取
$$
                 V=\frac{s u}{K a-s K u},\qquad 0<s\le1/8 .
$$
逐点看该式。它至多 $C_a\eta^{-\epsilon}$，且 $T=(I+V K)^{-1}$ 给 $Ta=a-s u$ 及 $|h|=|(I-T)u|\le 2s u$。这一步只用 $K$ 的非负性，在 $\{u=0\}$ 上直接读零。

对 $m=0,1$，负四阶累积量在两列后验闭锥标记
$$
           (g_+,g_-)=((m+2)a, m a),\qquad
           (g'_+,g'_-)=(2u,0)
$$
上第一方向取三次、第二方向取一次，非负性逐报告成立。确实横向真实报告保留[实锥](../blocktilt/boost.md#实锥)，其单腿对数导数的三次项非正。实际指数中的列均除以 $\sqrt n$，时间方向以 $-\mathrm i$ 读。应用[幂精度报告 (2)–(3)](../harmonic/power.md#结论)取这四枚标记。实际后验下四阶累积量与逆变换后原图相应量之差在一次均值至多
$$
                       C_a\eta^{4+c_0-4\epsilon}.
$$
为见该尺度，先同时把标记乘 $\eta^\epsilon$，其逆变换后两列分别为
$\eta^\epsilon(x,y),\,\eta^\epsilon(2u-h,h)$，其中
$x=(m+2)a-su,\ y=ma+su$，故逐点密度一致有界。固定阶极化后只须缩放回四次。选 $\epsilon$ 小于所引报告允许指数的一半及 $c_0/8$，令 $c=c_0/2$。由上式及逐记录符号，得确定的格点界
$$
         S_R(x,2u-h;y,y)+S_R(x,x;y,h)\ge -C_a\eta^{4+c}.
                                                                    \tag{3}
$$
报告是真实概率，故这里可直接取一次均值。

现在[两次横向报告 (4)–(5)](four.md#同一精度的两种起点)在每个所列固定 $s$ 都只多出加项 $C_{a,s}\eta^{4+c}$。具体地，先取 $m=0$，用
$S_R(a,u;u,u)\le\sqrt{S_R(a,a;u,u)d_R(u)}$ 吸收，得到
$$
           d_R(u)+S_R(a,u;u,u)\lesssim S_R(a,a;u,u)+\eta^{4+c}.
$$
再取 $m=1$ 和另一个更小的固定 $s$，由
$|S_R(a,u;a,u)|^2\le S_R(a,a;a,u)S_R(u,u;a,u)$，
得到
$$
                 S_R(a,a;u,u)\lesssim S_R(a,a;a,u)+\eta^{4+c}.
$$
代入 (1) 首行并逐项恢复 $b$ 的单位即得 (1)。

## 同一大纪录下的内尺度

写 $X_s=\sum_{Q_s}G$，这里 $G$ 用原格点磁二点，$Q_s$ 为以原点为中心、半边长 $s$ 的格盒。令 $\Delta_s$ 为相应常数盒窗的**方差归一**四阶亏损。取大盒为 $Q_R$，故 $\Delta_R\asymp\eta^4$，由[主窗上下界](spaced.md#结论)、常数盒窗的方差和非负窗的亏损单调性可知。存在固定 $\lambda>0$，对一切 $R\eta^\lambda\le r\le R$，
$$
       \boxed{\qquad
             \frac{\Delta_r}{X_r/r^3}
                      \lesssim \frac{\Delta_R}{X_R/R^3}.
              \qquad}                                              \tag{4}
$$
内端不必是纪录。若 $r$ 也为宽纪录，则 (4) 等价于
$\Delta_r/g_r\lesssim\Delta_R/g_R$，$g_s=G(0,s e_1)$。

取 $b=\mathbf1_{Q_r}$，$\delta=r/R$。由[大端普通增长](../twoplane/regular.md#结论)与轴向上界，
$$
           p\asymp X_r/X_R,\qquad
           b^\top K b/n\asymp\delta^3 p,\qquad
           p\gtrsim\delta^3 .
$$
具体地，对任意中心的同大或固定倍大格盒，以最大坐标的轴值上控二点，按壳求和至多 $C X_r$，也可在距原点 $O(r)$ 的部分直接用 $X_{C r}\lesssim X_r$。区间外的部分逐点用轴值乘体积。二次型下界用内半盒及 $X_{r/2}\gtrsim X_r$。最后一式只用大盒内二点的轴值正底。取 $3\lambda<\min(\epsilon,c)$，则 $P=p$，且 $p\eta^c\lesssim\delta^3$。将
$d_R(b)=\Delta_r(b^\top K b/n)^2$
代入 (1) 即得 (4)。它是原四阶量的上界，可与[以同一大窗的亏损控制荷比](../frame/span.md#结论)配合。
