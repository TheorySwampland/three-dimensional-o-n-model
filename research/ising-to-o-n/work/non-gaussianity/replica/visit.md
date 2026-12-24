# 两次角访问对横色旋转代价的限制

**研究推导，待复核。** 固定任意有限整数 $N\ge3$。取三维最近邻铁磁球面模型在[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。令 $z_i=s_i^1+\mathrm i s_i^2$，
$$
     G(i-j)=\langle z_i\bar z_j\rangle,\qquad
     g_R=G(Re_1),\qquad
     b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle .
$$
取任意非零非负光滑紧支窗 $\varphi$ 或一座固定实心盒的指标，$f$ 为 $\varphi(i/R)$ 除以单实色标准差，$X=\sqrt2\,s^1$，即 $\langle X_f^2\rangle=1$。在二进半径 $R$ 上要求
$$
           b_l\le C_0(R/l)^\rho b_R\quad(1\le l\le R),
                        \qquad 1<\rho<3 .
$$
则
$$
   \boxed{\qquad
    1-\tfrac13\langle X_f^4\rangle
       \ \gtrsim_{N,\rho,C_0,\varphi} \frac{b_R^2}{g_R}
          \left(\frac{R^3 g_R^2}{\log(2R)}\right)^{1/8} .
        \qquad}                                                      \tag{1}
$$
不假定 W、增边单调性或各色振幅的共同格条件。特别，若 $R^3 b_R$ 上增长指数为二，可取趋于无穷的纪录使 $g_R,b_R=R^{-1+o(1)}$，此时 (1) 给 $R^{-7/8+o(1)}$ 的下界。对三、四分量已有更强的[逐面估计](../discovery/tilt/axis.md)。对于更高分量，这个幂优于[同窗三腿](../bubble/probe.md)在同样尺度直接给出的 $g_R$ 阶。它仍允许亏损趋零。

比较 [Ising I 的有限图步骤](../../ising-i/transfer.md#四点证明)。下文在冻结其余坐标的圆周上使用双副本的一访和二访。改用[横色旋转](../elliptic/test.md)将代价计入磁亏损，不要求双副本完整相交受四点控制。条件核中保留弱外端的比值对这一步有用。

## 一张有限图上的费用

先取任意有限连通零场球面铁磁图。$Z=\sqrt2\,s^2$，$Y=\sqrt2\,s^3$。$D$ 是 $n$ 个点的非空集合。设 $0<g\le C$，非负窗 $f$ 满足
$$
    \mathbb E X_f^2\lesssim1,\qquad
    f_i\gtrsim h,\qquad h=1/(n\sqrt g)\quad(i\in D).
$$
令 $\delta=(\mathbb E X_f^2)^2-\mathbb E X_f^4/3$。帽号表示给定 $X,Z$ 平面外的所有实坐标。记
$$
   Q_{ij}=\widehat{X_i X_f Z_j Z_f},\qquad
   U_{ij}=\widehat{X_i Z_i X_f Z_j},\qquad
   I_i=Q_{ii},\qquad r_i=\widehat{X_i X_f} .
$$
由[横色报告的 Hessian 不等式 (2)](../elliptic/test.md#只保留一份真正的横坐标)，在 $D$ 中取真实横色、权为一，再把资料加细到上述全部坐标，有
$$
           \left(\sum_{i\in D}\mathbb E I_i\right)^2
                      \le N^2\delta\,\mathbb E
                           \sum_{i,j\in D}\frac{U_{ij}^2}{Q_{ij}}.    \tag{2}
$$
给定投影后写 $z_i=\lambda_i w_i$，$\lambda_i\in(0,1]$ 几乎处处，$w_i$ 为单位圆自旋。这张条件图的边强已乘两端的 $\lambda$，令 $a_{ik}=\widehat{w_i\bar w_k}$，$a_{ii}=1$。对任意固定 $r>4$ 置
$$
      B_i=\sum_{k\in D}a_{ik}^r,\qquad
              L=\frac1n\sum_{i\in D}\mathbb E B_i .
$$
将证
$$
   \boxed{\qquad
       \mathbb E\sum_{i,j\in D}\frac{U_{ij}^2}{Q_{ij}}
                \lesssim_r n^2 g\,
                 \min\left\{1,\left(\frac L{ng^2}\right)^{1/(r-1)}\right\}.
         \qquad}                                                      \tag{3}
$$
常数也依赖两项窗假设的常数。点位可以与磁端重合，不要求图在某一温度或有平移对称性。

## 两种单访

本节固定全部投影。令
$$
 \begin{gathered}
       V=\widehat{|z_f|^2},\qquad m_i=\widehat{w_i\bar z_f},
       \quad r_i=\lambda_i m_i,\qquad
       I'_i=\widehat{w_i^2\bar z_f^2},\quad
       Q'_{ij}=\widehat{w_i w_j\bar z_f^2},\quad
       H_{ij}=\widehat{w_i^2\bar w_j\bar z_f}.
 \end{gathered}
$$
上述角矩都非负，有 $m_i>0$。两轴旋转给出
$$
        Q_{ij}=\tfrac12\lambda_i\lambda_j Q'_{ij},
         \qquad U_{ij}=\tfrac12\lambda_i^2\lambda_j H_{ij} .
$$
需要以下三个比较。
$$
        I'_i\ge m_i^4/V,\qquad
        Q'_{ij}\ge I'_i m_j/(2m_i),\qquad
                   H_{ij}\le m_i a_{ij}.                            \tag{4}
$$
第一项是[两份角度的 Gram 比较 (2)](../elliptic/forecast/gram.md#两份角度)，除去两边的 $\lambda_i^4$。第二项用[同号两腿](../traceaxis/active.md#一访的矩阵)，$mm^{\mathsf T}-Q'/2\succeq0$。由二阶子式，
$$
       Q'_{ij}/2\ge m_i m_j-
               \sqrt{(m_i^2-I'_i/2)(m_j^2-I'_j/2)}
               \ge I'_i m_j/(4m_i).
$$
第三项是[单圆图拆点](../../switch/identity.md#拆点与一次访问)中的 $[b_i^2]\le[n b_i]$，对另一端按 $f$ 求和并在该端带回 $\lambda$。亦可用[正场的条件圆周比较 (4)](../../uniform-phase-diagram/arm/rotation.md)，令场为 $t f$ 后在 $t=0$ 取一次项。

定义
$$
            A_{ij}=\frac{f_j\lambda_j H_{ij}}{I'_i},
                    \qquad p_{ij}=\frac{m_i a_{ij}}{m_j}.
$$
$A$ 每行在全图求和为一。由[单份普通圆周链的一访](../../large-charge/universalwire.md#记号与结论)，它就是两端均按 $f\lambda$ 混合的普通链在访问 $i$ 的条件下，其中一端为 $j$ 的概率。另一方面，固定 $j$，在[双副本角开迹](../../ising-i/trace.md#结论)上从 $j$ 到窗 $f\lambda$，以总质量 $m_j$ 归一，则 $p_{ij}$ 是这份开迹访问 $i$ 的概率。这两种访问不在同一个样本空间。

对 $i,j\in D$ 写 $T_{ij}=U_{ij}^2/Q_{ij}$。用 (4) 得到
$$
   T_{ij}\le \lambda_i^3\lambda_j
                     \frac{m_i H_{ij}^2}{I'_i m_j}
       \le \min\left\{\frac{\lambda_i^3 m_i}{f_j}A_{ij}p_{ij},\ \frac{V a_{ij}p_{ij}}{m_i^2}\right\} .       \tag{5}
$$
右侧第一式保留行和一，第二式允许按 $j$ 数出容易回到的起点。这一对上界与[正场转动中的三条估计](../../uniform-phase-diagram/arm/rotation.md)相关，这里额外保留了双副本访问概率。仅使用第一式和 $p_{ij}\le1$，由
$\sum_{i\in D} r_i\le V/(\inf_D f_i)$ 已得 (3) 中不带幂的上界。

## 哪些起点能有较大的返回概率

按 $m_i\in[s,2s)$、$p_{ij}\in(t/2,t]$ 对 $D\times D$ 分组，$s=x\sqrt g$，$x$ 取二的任意整数次幂，$t=1,1/2,1/4,\ldots$。固定一组，再固定 $j$，记合格的 $i$ 集合为 $E_j$。在上述双副本开迹的概率下，任意 $i,k\in E_j$ 有
$$
       \Pr(i,k\text{ 均被访问})
                \le 2 a_{ik}\frac{m_i a_{kj}+m_k a_{ij}}{m_j}
                  \le 8 t a_{ik}.
$$
第一步正是同一条双副本开迹的[二访上界](../../ising-i/trace.md#双访)，已对远端求和。对任意支在 $E_j$ 的非负权 $v$，取加权访问数的一、二阶矩，得
$$
       t\Big(\sum_i v_i\Big)^2\le 32\sum_{ik}v_i v_k a_{ik}.
$$
按 $v_i v_k/(\sum v)^2$ 用 Jensen 后取 $v_i=1/B_i$ 于 $E_j$。由 $2v_i v_k\le v_i^2+v_k^2$，
$$
     (t/32)^r\Big(\sum_i v_i\Big)^2
          \le \sum_{ik}v_i v_k a_{ik}^r
          \le \sum_i v_i^2 B_i=\sum_i v_i .
$$
故 $\sum_{i\in E_j}1/B_i\lesssim_r t^{-r}$。对 $j$ 求和并保留 (5) 中的 $a_{ij}$，由 Hölder 有
$$
    \sum_j\sum_{i\in E_j} \frac{a_{ij}}{B_i}
       \le\left(\sum_{i,j\in D}\frac{a_{ij}^r}{B_i}\right)^{1/r}
         \left(\sum_j\sum_{i\in E_j}\frac1{B_i}\right)^{1-1/r}
       \lesssim_r n t^{1-r}.                                       \tag{6}
$$
这里不用每行的期望最大值，第一括号内的和恰为 $n$。

## 合并两份代价

令 $S(x,t)=\mathbb E\sum_j\sum_{i\in E_j} T_{ij}$，$j$ 只在 $D$ 内求和。先仅按 (5) 第一式支付，用 $\sum r_i\le V/(\inf_D f_i)$ 时只在 $D$ 内求和，再用 $\mathbb E V\lesssim1$，得到
$$
       S(x,t)\lesssim (t/h)\min\{n s,1/h\}
                           \lesssim n^2g\,t\min(x,1).
$$
再对 (5) 两式取几何平均，在第一项放 $B_i$、第二项放 $1/B_i$，用 Cauchy 和 (6) 得
$$
 \begin{aligned}
       S(x,t)&\lesssim
          \left(\frac{t s}h\mathbb E\sum_{i\in D}B_i\right)^{1/2}
          \left(\frac{t}{s^2}\mathbb E
                     V\sum_j\sum_{i\in E_j}\frac{a_{ij}}{B_i}\right)^{1/2}\\
          &\lesssim_r n^2g\,
                 t^{(3-r)/2} x^{-1/2}\left(\frac{L}{ng^2}\right)^{1/2}.
 \end{aligned}
$$
对 $t$ 求两式较小值的和。两条几何级数斜率异号，在交点两侧分别求和，得到
$$
       \sum_t S(x,t)\lesssim_r
        n^2g\left(\frac{L}{ng^2}\right)^{1/(r-1)}
                          x^{-1/(r-1)}\min(x,1)^{(r-3)/(r-1)} .
$$
因为 $r>4$，还可对 $x$ 求和得到 (3)。

## 三荷与三维

对任意固定整数 $q\ge1$，若各点入射耦合之和一致有界，则
$$
           \mathbb E a_{ik}^{q^2}
               \lesssim_{N,q} \langle z_i^q\bar z_k^q\rangle
               \lesssim_q G(i-k)^q .                              \tag{7}
$$
先在条件圆周使用[整数荷的二次幂下界 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)，上控为 $\widehat{w_i^q\bar w_k^q}$。补回 $\lambda_i^q\lambda_k^q$ 只付常数。确实给定其余位置的平面外投影时，这两处的半径条件律相对独立球面先验上下有界，常数只依赖耦合度界。角矩随两处半径递增，由圆周 Ginibre 正关联。故限到两处半径至少 $1/2$ 时保留正常数倍的均值，在该处补回即可。同点时只需一次单点下界。后一步用[同平面多荷积和式 (1)](../discovery/charge.md#带重数的两端)。式 (7) 在有限图上也成立，此时普通核写 $G_{ik}$。

取 $r=9$，在三维端点上 $L\lesssim \log(2R)$，由 (7) 对 $q=3$ 及[普通核的轴向上界](../../continuity/prediction.md#逐点的尺度比较)求和。准确说，固定 $R$ 先在充分大的偶周期图上使用 (2)–(7)，只要有限多个普通矩逼近全格值就有这个上界，并不对条件图断言空间衰减。

取 $D$ 为 $\varphi$ 严格正的一小盒在格点上的放大，令 $g=g_R$，$n\asymp R^3$。由[二荷纪录的普通增长及三点壳 (1)–(2)](../twoplane/regular.md#结论)，有 $f_i\gtrsim 1/(n\sqrt{g_R})$ 于 $D$ 且 $\mathbb E I_i\gtrsim b_R$。具体地，先取固定小二进比例 $l/R$，使每个 $i\in D$ 加上该文在半径 $l$ 所需的壳仍在 $\varphi$ 正下界内。该文的壳可用[同侧加强 (2)](../discovery/front.md#把两枚磁端留在同一侧)证明中的全分量四盒论证，外半径始终可取 $3l$。$l$ 处纪录常数只增加固定倍数，$g_l\asymp g_R$ 且 $b_l\ge b_R$。若 $\rho\le3/2$，先增至 $(3/2,3)$ 内的固定指数。于是三点下界中只保留这两条壳内的磁腿即可。最后令周期图趋于全格，左边仅涉及原图磁矩，(2)、(3) 给出 (1)。
