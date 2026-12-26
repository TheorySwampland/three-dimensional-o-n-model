# 任意弱探针的整行相对平方误差

**研究推导，待复核。** [反向实场](../plateau/current.md)在带场桥上已有整行二阶型估计。[远端列](../positive/column.md#将场强移回零并换窗)也用过四次矩传回零场。无场时同时给各个探针除回自己的初始响应，先对探针取加权二次范数，再对实际桥取一次均值，仍有统一的小幂。可在给出全部前缀后再读，故在[总变差对齐](../returnpath/align.md)中还能把末图行的预测换回初图。这里区分末图行的条件平均和当前余图本身的二点。

## 有限图

取任意有限零场铁磁球面图，固定有限整数 $N\ge2$，各腿含实际半径。用单实轴二点 $V$，非负 $f$，按 $V(f,f)=1$ 规范。令
$$
     \Delta=1-\langle X_f^4\rangle/3,\qquad
             \lambda=\Delta.
$$
用 $f\to f$ 普通桥的概率，$q_*$ 为扣完后的表，$V_*$ 是相应二点。任给有限批非负窗 $g_i$，只需 $W_i=V(g_i,f)>0$。给指标集上任意概率 $\pi$，置
$$
             Y_i=\frac{V_*(g_i,f)}{W_i},\qquad
        M_{\sigma,i}=\mathbb E[Y_i\mid\mathcal H_\sigma] .
$$
$\mathcal H_\sigma$ 为真实前缀，允许读入真实终点以后才停止。取任意 $1<p<2$，则
$$
 \boxed{\begin{aligned}
    &\mathbb E\|Y\|_{L^2(\pi)}^2\le C,\\
    &\mathbb E\sup_\sigma\|M_\sigma-\mathbf1\|_{L^2(\pi)}^p
                       \le C_p\lambda^{(2-p)/6}.
 \end{aligned}}                                                      \tag{1}
$$
常数不看探针数、$\pi$ 或各 $W_i$ 的下界。第二行在读完以后特别给出 $Y$ 的相对平方误差依概率趋零。它还允许先看前缀再选任意满足 $\sum_i\pi_i b_i^2\le1$ 的有号系数，检验 $\sum_i\pi_i b_i(M_{\sigma,i}-1)$。

### 先不追求小量

记 $U_i(t),u_i(t)$ 分别为末图、原图在第一轴加 $t X_f$ 后重读第二轴 $(g_i,f)$ 二点，再除以同一 $W_i$。相应配分相对各自零场为 $P_*(t),P(t)$，置 $R_t=P_*(t)/P(t)$。由[反向实场 (1)](../plateau/current.md#带场的二次型界)逐点用非负探针，
$$
     \mathbb E[R_t\|U(t)-u(t)\|_2^2]\le 2/t^2.                       \tag{2}
$$
下标二均取 $\pi$ 范数。另记 $V_*=V_*(f,f)$，
$\Delta_*=V_*^2-\langle X_f^4\rangle_*/3$。按[单腿谱表示](../traceaxis/tilt.md#最大根不能独自承担全部损失)及旋转 Ward 恒等式，逐表有
$$
  0\le U_i(t)\le Y_i\le(1+s\sqrt{\Delta_*})U_i(t),
           \qquad (1+s\sqrt\Delta)^{-1}\le u_i(t)\le1,
                      \qquad s=t^2/2 .                             \tag{3}
$$
事实上带场横向二点就是同向磁化除以 $t$，相对其零场值是 $1/(1+s a)$ 的概率平均，$a$ 不超过所在图同窗亏损的平方根。若末图响应为零，三项均为零。

取 $t=1$。一方面 $\sqrt{\Delta_*}\le V_*$，另一方面由矩级数的二阶、四阶项及 Jensen，
$$
         P_*(1)\ge 1+V_*/2+V_*^2/24\gtrsim(1+V_*)^2 .
$$
初图 $P(1)\le e^{1/2}$，且 $\mathbb E R_1\le1$，见所引反向实场页。由此 $\|Y\|_2^2\le C R_1\|U(1)\|_2^2$，代入 (2) 得到 (1) 第一行。

### 在好表上加大场强

由[两场亲和度 (6)](../plateau/affinity.md#同窗方差的线性界)及同窗量的精确一阶、二阶矩，
$$
   \mathbb E[(V_*-1)^2+\Delta_*]\le C\lambda .                      \tag{4}
$$
为说明第二项，$\mathbb E V_*=1-\Delta$，
$\mathbb E[\langle X_f^4\rangle_*/3]=\langle X_f^6\rangle/15
\ge1-3\Delta$，末步由单变量根乘积。具体地，将每个根参数看作一个原子的质量，指数前因子视作无原子质量，合计一。三次归一矩是三次独立抽样不重复的概率，两次重复的概率为 $\Delta$，按三对取并即可。

令 $t\ge1$，好表条件为 $|V_*-1|+\sqrt{\Delta_*}\le t^{-2}$，坏表概率至多 $Ct^4\lambda$。好表上
$$
    \log R_t\ge s(V_*-1)-s^2\Delta_*/2\ge-C,
$$
用两张表的单变量根乘积。由 (3) 有
$$
     \|Y-\mathbf1\|_2
       \le C\|U(t)-u(t)\|_2+C t^2(\sqrt{\Delta_*}+\sqrt\Delta)
                             \qquad\text{于好表}.
$$
故好表上这份范数的均方积分至多 $C(t^{-2}+t^4\lambda)$。坏表上用第一行的全局二阶界。取 $t=\lambda^{-1/6}$，用 Hölder 得
$$
    \mathbb E\|Y-\mathbf1\|_2^p
           \le C_p(\lambda^{p/6}+\lambda^{(2-p)/6}).
$$
对 $1<p<2$ 由向量值鞅极大不等式得到所求。
读完时还得到 $\mathbb E\|Y-\mathbf1\|_2\le C\lambda^{1/6}$。若要把极大值放入一次均值，可用弱一阶界和全局二阶界分别在小、大门槛积分，得 $C\lambda^{1/6}\log(e/\lambda)$。

## 旧桥的起窗也任意弱

改用 $w\to f$ 的归一普通桥，$W=V(w,f)>0$ 可任意小。设探针为任意非负分拆 $\sum_i g_i=f$，取 $\pi_i=W_i=V(g_i,f)$。零质量项略去。令
$$
       \epsilon_w=1-\langle X_w X_f^3\rangle/(3W)
                                \in[0,\sqrt\Delta],\qquad
       \lambda=\Delta+\epsilon_w .
$$
则 (1) 两行均仍成立。专取 $g_i=f_i\delta_i$，这就给出
$$
   \mathbb E\sup_\sigma\left(
       \sum_i\frac{f_i}{V(i,f)}
          |\mathbb E[V_*(i,f)\mid\mathcal H_\sigma]-V(i,f)|^2
                         \right)^{p/2}
                   \le C_p(\Delta+\epsilon_w)^{(2-p)/6} .           \tag{5}
$$
权为零的标号不属于这个和。整行估计只按分拆求和一次，允许 $w$ 也正好是一枚格点。

确实在[一根弱腿的带场行公式](../arrival/linear.md#一根弱腿的两场亲和度)中，以 $K_{ab}(H)$ 表在纵向实场 $H$ 下的横向二点，$m_g(H)$ 表纵向磁化。对任一非负 $g$ 有
$$
 \begin{aligned}
 &\mathbb E R_t\big(K^{*}_{fg}(tf)-K_{fg}(tf)\big)^2
               \le \frac{-2}{Wt^3}\partial_g K_{wg}(tf)\\
 &\hspace{19mm}\le \frac{2}{Wt^3}K_{wg}(tf)m_g(tf)
               \le \frac{2}{Wt^2}K_{wg}(tf)V(g,f).
 \end{aligned}
$$
中间一步舍去 $\langle Y_wY_g X_g\rangle_{tf}\ge0$，由正实场配对正性成立。末步用 (3) 及 Ward 恒等式。把 $g=g_i$ 的各式除以 $W_i$ 再相加，$\sum_i K_{w g_i}(tf)=K_{wf}(tf)\le W$，故仍得 (2)。此外 $\mathbb E R_t=K_{wf}(tf)/W\le1$，(4) 用[弱腿的同窗加强 (3)](../arrival/linear.md#结论)，右侧正是 $C(\Delta+\epsilon_w)$。其余论证不变，$\lambda\ge1$ 时用全局二阶界即可。

更一般地对每份图和每个 $t$，(2) 右边可用
$$
                  \frac{2}{Wt^2}\sum_i \pi_i
                                   \frac{K_{wg_i}(tf)}{V(g_i,f)} .
$$
此式不要求 $g_i$ 构成分拆，但右边未必一致有界。

## 支配窗以下及真点起步

在任一图列上取 $V(F,F)=1$，$F\ge0$，$\Delta(F)\to0$，$w,f,h$ 为 $[0,F]$ 内的非负端窗，$V(w,f)$ 有正底。实际读 $w\to f$，归一成概率。对 $1<p<2$ 有
$$
 \mathbb E\sup_\sigma
   \left(\sum_i\pi_i
    \left|\frac{\mathbb E[V_*(g_i,h)\mid\mathcal H_\sigma]-V(g_i,h)}
                     {V(g_i,F)}\right|^2\right)^{p/2}\longrightarrow0 .
                                                                    \tag{5}
$$
确实把 $h$ 写为 $(F+h)-F$，先不取条件平均，分别用 $F+h,F$ 作大窗。旧桥各被大窗桥支配，方差归一只损常数，且 $V(g_i,F+h)\le 2V(g_i,F)$。由[同号两腿的放大](../spur/mixed.md#受控子窗)，两个大窗的归一亏损均趋零。然后才在实际概率下取条件期望及极大值。任意有号 $|h|\le F$ 可再拆一次。

取[一访夹逼](heat.md#结论)的三维零场最近邻单位球面，固定有限 $N\ge3$，偶周期磁化率端点及该温度的周期热力学极限，W 及宽二荷纪录共同子列，先热力学后格距。给任意固定紧集 $K$，取单点探针 $\delta_i$，$i/R\in K$，$w,f$ 为非负非零光滑紧支磁窗，$h$ 为任一光滑紧支磁窗。用覆盖所有窗的大窗，$V(i,F)\lesssim_K\sqrt{g_R}$，由磁核行和即得。因此
$$
 \boxed{\quad
   \mathbb E\sup_\sigma
     \left[\frac1{R^3g_R}\sum_{i/R\in K}
       \left|\mathbb E[V_*(i,h)\mid\mathcal H_\sigma]-V(i,h)\right|^2
     \right]^{p/2}\to0 .
        \quad}                                                       \tag{6}
$$
可先在覆盖 $K$ 的一座固定盒用均匀概率。这里原图的行本身可换成 $\sqrt{g_R}(G*h)(i/R)$，由磁核收敛即可。

(7) 允许 $w=\delta_{x_R}/\sqrt{g_R}$，$x_R/R\to x$。先证未取条件均值的版本。按[整体平移](level.md#平移给出的整条路)，把起点移入一座光滑体窗，$K$ 放大为统一紧集，终窗放大为统一非负包络。只剩探针 $h$ 的平移，按平移向量的一张固定有限网选定，每个候选窗的误差按 (6) 趋零。网宽 $\epsilon$ 给每处探针权至多 $C\epsilon$ 倍某一固定正包络的误差，由二点正性及同一包络在 (6) 下的有界性，回到 (7) 所用范数时也至多 $C'\epsilon$。先取格距极限，再缩网即可。最后在真点起步的原概率下取条件平均。

(7) 给所有已知前缀资料可测的符号和权，权在格点体积单位下的二次范数须有界。它不直接给真实终点 $I$ 处的 $V_*(I,h)$，因为在 $I$ 取一枚单位点质量的这份二次范数并不有界。
