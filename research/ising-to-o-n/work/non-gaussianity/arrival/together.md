# 任意两外点的常数系数和命中上界

**研究推导，待复核。** 沿用[双远端](square.md)的三维最近邻球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W，内外两个可积二荷牛顿尺度 $r\ll s$ 满足
$$
                     s g_s/(r g_r)\to1,\qquad c_s/c_r\to1 .
$$
这里只要求 $w,w'$ 在外环带 $as\le |w|_\infty,|w'|_\infty\le As$ 内，**不限制它们的互距**，包括两枚同点腿。仍用 $W_w=V(0,w)/\sqrt{g_r}$。先取热力学极限。固定进一步子列使
$$
                    \theta=\lim \frac{T_0(w,w')}{c_s}
$$
存在，这个比有界，见[同号远腿 (2)](remote.md#任意固定数目的同号远腿)。此处 $\theta$ 为两外腿的系数，与分量数的一半无关。内窗按尺度 $r$ 取。下列结论可按 $W_wW_{w'}$ 作非负混合，系数也按同一权平均。

## 结论

对任意光滑紧支内磁窗 $f,g$，写 $h(f)=\int f$。则
$$
      \boxed{\qquad
        0\le\theta\le1,\qquad
        \frac{\langle z_f z_g\bar z_w\bar z_{w'}\rangle}
                              {2 W_w W_{w'}}
                      \longrightarrow\theta\,h(f)h(g).
           \qquad}                                                  \tag{1}
$$
对任意内盒 $B$ 的[有号测度](project.md) $\mathcal S_T$，有[盒内有界特征函数式 (3)](square.md#结论)右侧乘 $\theta$ 的版本。实际格步桥的命中上界同步改进为
$$
             \boxed{\quad
                      \limsup\|\nu_B\|\le\theta\,\operatorname{cap}(B),
                   \quad
           d\nu_B=\mathbf1_{\{\gamma\text{ 命中 }B_r\}}
                                d\mu_{ww'}/(W_wW_{w'}) .
                      \quad}                                        \tag{2}
$$
互离外点的 $\theta=1$。两外点相同时 $T_0(w,w)=K_{\rm lat}(w)/(2V(0,w)^2)$，故 $\theta=\lim c_s$，可为零。这一结论用外端分离二荷核 $K=G^2$、$\alpha=1/\sqrt2$。在 $\theta=0$ 时 (2) 只读 $W_w W_{w'}$ 单位，不主张除以更小的一访份额仍有同样上界。

## 平移不变的缺口

只须处理 $|w-w'|_\infty/s\to0$。采取[小对角公式 (3)](cluster.md#把小对角公式反过来读)的进一步子列，记极限双线性式为 $d_*$，
$$
        \Delta(f,g)=h(f)h(g)-d_*(f,g)\succeq0 .
$$
该页只在要得到全部结论时使用 $d_*=h\otimes h$，小对角结论与[二次磁源公式 (5)](square.md#两枚同号腿的磁源次数)允许一般的 $d_*$。

$d_*$ 对两个测试的共同平移不变。确实把 $z_f z_g$ 和 $\bar z_w\bar z_{w'}$ 在 $s$ 级间隙处分开，按[正距离微分](../../continuity/prediction.md#跨空带的微分)平移 $O(r)$。内侧、外侧各自的反射范数至多为 $C_{f,g}g_s/g_r$ 和 $C g_s$。两处都用同号两腿的四点配对界，所有可用的异号配对都跨越 $s$ 级正距。除去 $W_wW_{w'}\asymp g_s^2/g_r$，误差为 $O(r/s)$。整数平移的取整误差由内窗 $L^1$ 界支付。也有
$$
       \frac{B_i(w,w')}{W_wW_{w'} b_r}
                       \longrightarrow\alpha\theta\qquad (i=O(r)).
                                                                    \tag{3}
$$
在同一反射处用单点的 $z_i^2$，内侧范数变为 $O(b_s)$，外侧不变，小号上界正好保留 $c_s$。按 $T_0(w,w')$ 的定义在 $i=0$ 计算即可。

## 以零积分磁窗逐盒求和

若 $h(f)=0$，现证 $d_*(f,f)=0$。取 $M\ge2$ 及 $B=[-M,M]^3$。$f_j$ 是 $f$ 按位于 $B$ 内的整格向量作平移，支撑留在 $B^\circ$，取 $\asymp M^3$ 个这样的窗。在内尺度极限的磁场上，记
$$
                   H_M=\sum_j [(X^1(f_j))^2-(X^2(f_j))^2] .
$$
未叠加有号权时 $\|H_M\|_2\lesssim_f M^{3/2}$。事实上相距 $d$ 的两窗因各自积分为零，协方差至多为 $C_f(1+d)^{-3}$，在牛顿核上各用一次差分即可。平方可和。

取 $T=E_{11}-E_{22}$。在这组有限磁窗上的 $\mathcal S_T$ 极限相对于高斯有一个二阶 Wick 多项式密度 $J_M$，见[小对角的差商证明](square.md#在一枚真实二荷上定出缺口的对角)。实际上
$$
                      \|J_M\|_2\lesssim_N M .
$$
的确[盒内投影界](project.md#在一根轴上展开外桥)给
$\limsup\|\mathcal S_T\|_{\rm TV}\le C_N\operatorname{cap}(B)$，因为两份实际预测的归一平方范数都趋于 $N\operatorname{cap}(B)$。容量按边长一次缩放。二阶高斯多项式的二阶和一次范数比较与窗的个数无关，即得所需界。另一方面，(5) 型的二次磁源公式及平移不变性给
$$
                 \mathbb E[J_M H_M]=4\sum_j d_*(f_j,f_j)
                                     =4\,\#\{j\}\,d_*(f,f) .
$$
故 $M^3 |d_*(f,f)|\lesssim_f M^{5/2}$。令 $M\to\infty$ 得证。这里先固定 $M$ 取格距极限，所有固定盒、平移表同时取得，未假定内尺度的误差对增大盒一致。

于是 $\Delta$ 在 $h$ 的核上为零，半正定性给 $d_*=a\,h\otimes h$，$0\le a\le1$。用[小对角公式](cluster.md#把小对角公式反过来读)与 (3)，得 $a=\theta$。磁场上的二阶密度因此恰是 $\theta\,\mathbf m^{\mathsf T}T\mathbf m$ 在有限窗上的条件期望，$\mathbf m$ 为容量势对应的磁高斯向量。盒内点分裂如前给出有界磁窗及无迹张量的特征函数公式。

## 利用条件协方差矩阵的正性

采用[无迹投影](project.md#在一根轴上展开外桥)的 $M,M',R,C$，此处 $M,M'$ 表两个归一化的实际磁预测，
$$
      C=\operatorname{sym}(M M'^{\mathsf T})-R\succeq0,\qquad
           \mathbb E\operatorname{tr}C
                   =\mathbb E M\cdot M'-N\|\nu_B\|.
$$
对盒内磁窗的任一固定有界连续读数，$\operatorname{tf}C$ 与它的联合一次积分趋于 $(1-\theta)\operatorname{tf}(\mathbf m\mathbf m^{\mathsf T})$ 的相应读数，因为第一项有强预测，第二项已由 (1) 在无迹方向计算。

取 $\mathbf m_j$ 为用盒内固定光滑磁窗作的容量预测逼近，先用其格点版本。对 $\epsilon>0$，令
$$
  P_j=\frac{N-1}{N}I-
                  \frac{\operatorname{tf}(\mathbf m_j\mathbf m_j^{\mathsf T})}
                             {|\mathbf m_j|^2+\epsilon}\succeq0.
$$
从 $\mathbb E(P_j:C)\ge0$，先格距后逼近，再送 $\epsilon\downarrow0$，得到
$$
    \frac{N-1}{N}\liminf\mathbb E\operatorname{tr}C
       \ \ge\ (1-\theta)
         \mathbb E\frac{\|\operatorname{tf}(\mathbf m\mathbf m^{\mathsf T})\|_{\rm HS}^2}
                           {|\mathbf m|^2}
       =(1-\theta)(N-1)\operatorname{cap}(B).
$$
代回迹的等式即得 (2)。这里用的是迹恰为 $N-1$ 的测试矩阵，故不需 $\operatorname{tr}C$ 自身的高矩或条件集中。
