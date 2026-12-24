# 一枚未读端下的零场一访逐位置误差

**研究推导，待复核。** 用[纵场桥 (1)–(2)](../tensor/field.md#有限图的单边式)及[一枚额外根](../tensor/prefix.md#整条后验同时控制)。任意零场有限铁磁球面图列，固定整数 $N\ge3$。对实际半径图 $q$ 取 $X_i=\sqrt{2q_i}\,s_i^1$，$z_i=\sqrt{q_i}(s_i^1+\mathrm i s_i^2)$。以 $V_q$ 为单实色二点。初图下标略去。固定非负的两端 $w,f$，令
$$
  V(f,f)=1,\qquad V(w,f)>0,\qquad
                  1-\langle X_f^4\rangle/3\to0 .
$$
按 $w\to f$ 的[普通桥](../traceaxis/active.md#普通链的绝对时间)概率读实际步列和时间。$q_\tau$ 是只扣掉已用时间的当前图，$q_*$ 为走完以后的余图。$\mathcal H_\tau$ 不预读终点，停时可在停留内部。写
$$
 \begin{aligned}
  B_i^q(g,h)&=\tfrac12\langle z_i^2\bar z_g\bar z_h\rangle_q,
  &B_i^q&=B_i^q(f,f),\\
  M_{\tau,i}&=\mathbb E[B_i^{q_*}\mid\mathcal H_\tau],
  &Z_{\tau,i}&=\mathbb E[T_i-T_i^{<\tau}\mid\mathcal H_\tau],\\
  \delta_\tau&=(V_{q_\tau}(f,f)-1)_+ .
 \end{aligned}
$$
其中 $T_i$ 是整条桥在 $i$ 的实际时间。取确定性权 $\phi_i\ge0$，用 $\|u\|_\phi=\sum_i\phi_i |u_i|$。假设
$$
 \mathbb E(V_{q_*}(f,f)-1)_+\to0,\qquad
       \sup\mathbb E\left(\|B^{q_*}\|_\phi+\|T\|_\phi\right)^j<\infty
                            \quad(j\ge1\text{ 固定}).
$$
这些假设都只在走完时或整条路径上检验，不含对 $V(w,f)$ 的下界。

## 结论

对每个固定 $1\le p<\infty$，有
$$
  \boxed{\begin{aligned}
   &\sup\mathbb E\sup_\tau\|B^{q_\tau}\|_\phi^p<\infty ,\\
   &\left\|\sup_\tau\sum_i\phi_i
      \operatorname{dist}\!\left(B_i^{q_\tau}-M_{\tau,i},\
                                  [0,2\delta_\tau Z_{\tau,i}]\right)
                                     \right\|_{L^p}\to0 .
  \end{aligned}}                                                     \tag{1}
$$
最外层不带下标的上确界对图列取。$N=3,4$ 时进一步有
$$
   \boxed{\qquad
      \left\|\sup_\tau\sum_i\phi_i
             |B_i^{q_\tau}-M_{\tau,i}|\right\|_{L^p}\to0 .
      \qquad}                                                        \tag{2}
$$
这些式子允许按前缀选择任意逐位置的有界系数。比较对象是给定前缀的末图条件均值，尚未把各个末图真点读数换成原图常数。

## 当前图的两个根表

令 $s=t^2/2$，$t>0$，记
$$
   P_q(s)=\langle e^{t X_f}\rangle_q,\qquad
   B_i^{q,t}=\frac{\langle z_i^2 e^{t X_f}\rangle_q}{sP_q(s)} .
$$
第二式正是纵场中的未归一 $f\to f$ 一访，因 $z_i^2$ 的虚部在此场下均值为零。把 $P_q$ 的非正根的负倒数降序列成 $\lambda_1,\lambda_2,\ldots$，把 $\langle z_i^2 e^{t X_f}\rangle_q/(s B_i^q)$ 的相应参数记为 $\eta_{i,1},\eta_{i,2},\ldots$。若 $B_i^q=0$，则 $B_i^{q,t}=0$，该位置的 $\eta$ 全取零并略过根比较。其余位置有
$$
       \lambda_j\ge\eta_{i,j}\ge\lambda_{j+2},\qquad
     \frac{B_i^{q,t}}{B_i^q}
        =\frac{\prod_j(1+s\eta_{i,j})}{\prod_j(1+s\lambda_j)} .
                                                                    \tag{3}
$$
这是[保留两侧的交错 (4)](../../large-charge/uniformtilt.md#保留两侧的交错)，稳定逼近用[任意分量版](../../continuity/cone-source.md#两个独立荷源及定向作用)。两次在 $i$ 插入同向零腿时，关于 $t$ 的原点阶各增加一，故每步至多去掉一枚非零根。有限图的两份整函数关于 $s$ 的阶至多为半，没有额外一次指数。非连通图或零半径可在连通的正半径近似上先读无分母界。因而有
$$
  B_i^{q,t}\le B_i^q\le
       (1+s\lambda_1)(1+s\lambda_2) B_i^{q,t},\qquad
  \left|(1+s\lambda_1)B_i^{q,t}-(1+s\eta_{i,1})B_i^q\right|
         \le 2s\lambda_2(1+s\lambda_1)B_i^q .
                                                                    \tag{4}
$$
后式只需对 $j\ge2$ 的乘积比用 $(1+s\lambda_2)^{-1}(1+s\lambda_3)^{-1}$ 及一来夹。

令 $Q_\tau(s)=\mathbb E[P_{q_*}(s)\mid\mathcal H_\tau]$。对任意固定 $s>0$，
$$
     P_{q_*}(s)\to e^s\quad\text{于每个有限阶范数},\qquad
     \sup_\tau(|\lambda_1-\delta_\tau|+\lambda_2)\to0
                           \quad\text{依概率}.                     \tag{5}
$$
这里根参数读 $q_\tau$。确实[末图条件推论 (1)](../spur/change.md#只用末态的证明)给末图方差趋一及未归一四阶亏损趋零。$P_{q_*}(s)$ 的任意固定正整数次幂由 Jensen 上控为 $P_{q_*}(k^2 s)$，其期望至多 $e^{k^2s}$。这证明第一项。对 $Q_\tau$，一次、二次导数在零处由条件均值与 Doob 同时趋于一。其根参数 $\mu_j$ 满足 $\lambda_j\ge\mu_j\ge\lambda_{j+1}$，由[一枚未闭端的交错](../spur/lock.md#条件期望)在使用同向场单调性以前的部分，末图取相同两表。因此
$$
  \lambda_2^2\le\mu_1^2\le Q_\tau'(0)^2-Q_\tau''(0)=o_{\mathbb P}(1),
   \qquad 0\le\lambda_1-[V_{q_\tau}(f,f)-Q_\tau'(0)]\le\mu_1
$$
对全部停时同时成立。即得 (5)。另有 $\sup_\tau V_{q_\tau}(f,f)$ 的任意固定阶矩一致有界。因为[当前方差 (7)](../slow/return.md#当前图的结论)用 $C_N\mathbb E[V_{q_*}(f,f)\mid\mathcal H_\tau]$ 上控当前方差，末图方差各阶矩用实磁窗偶矩或上述指数矩即可。故 (5) 第二项也可用每个有限阶范数。

## 保留每个位置的两边

给整条桥改用密度 $P_{q_*}(s)/\mathbb E P_{q_*}(s)$，记其条件平均为 $\mathbb E_t$。令
$$
 M_{\tau,i}^t=\mathbb E_t[B_i^{q_*,t}\mid\mathcal H_\tau],
       \qquad Z_{\tau,i}^t=\mathbb E_t[T_i-T_i^{<\tau}\mid\mathcal H_\tau].
$$
由[纵场一访 (2)](../tensor/field.md#有限图的单边式)，同时有
$$
      M_{\tau,i}^t\le B_i^{q_\tau,t}
                 \le M_{\tau,i}^t+2Z_{\tau,i}^t/s .                \tag{6}
$$
所有 $L^p$ 估计仍在原桥概率下使用。改测度时分母 $Q_\tau(s)\ge1$，故 (4)、(6) 在 $s=1$ 时把 $\|B^{q_\tau}\|_\phi$ 上控为
$$
     (1+V_{q_\tau}(f,f))^2
        \mathbb E[P_{q_*}(1)(\|B^{q_*}\|_\phi+2\|T\|_\phi)
                                                 \mid\mathcal H_\tau].
$$
由 Hölder 和 Doob，这给 (1) 首行。对每个固定 $s>0$，还有
$$
    \sup_\tau\left(\|M_\tau^t-M_\tau\|_\phi
                       +\|Z_\tau^t-Z_\tau\|_\phi\right)\to0
                                  \quad\text{于每个有限阶范数}.     \tag{7}
$$
的确末图上 $\lambda_1\to0$，由 (4) 得 $\|B^{q_*,t}-B^{q_*}\|_\phi\to0$ 于各阶。将条件平均的分子与分母中的 $P_{q_*}(s)$ 用 (5) 换为 $e^s$，对分子误差先逐项取绝对值，再用同一个条件期望控制其加权和。$T_i^{<\tau}$ 已知，在改测度的差中相消。

写
$$
      D_{\tau,i}= B_i^{q_\tau}-M_{\tau,i},\qquad
      C_{\tau,i}=\eta_{i,1} B_i^{q_\tau}-\delta_\tau M_{\tau,i}.
$$
由 (4)–(7)，任意固定 $s>0$ 都有
$$
 \sup_\tau\sum_i\phi_i
    \operatorname{dist}\!\left(D_{\tau,i}+s C_{\tau,i},\
                         [0,\,2(\delta_\tau+1/s)Z_{\tau,i}]\right)
                 \to0\qquad\text{于每个有限阶范数}.                 \tag{8}
$$
因 $\sup_\tau\|D_\tau\|_\phi,\sup_\tau\|Z_\tau\|_\phi$ 及 $\sup_\tau\delta_\tau$ 各有所有固定阶矩，把 (8) 除以 $s$，先取图列上极限，后令 $s\to\infty$，得 $\sup_\tau\|C_\tau\|_\phi\to0$ 于各阶。重新取固定 $s$ 便可删去 $s C_{\tau,i}$。最后再送 $s\to\infty$，即得 (1) 次行。极大界可先在稠密的停留时刻及走步处使用，然后按右连续版本取上确界。$N=3,4$ 时[首根缺口 (2)](../spur/lock.md#单腿交错的首根缺口与所有前缀的亏损)给 $\sup_\tau\delta_\tau\to0$ 依概率，由高矩也在所有固定阶成立，得到 (2)。

## 在内尺度换终点

在三维最近邻零场球面、偶周期端点 $\beta_*$ 的 W 下，取[单远端时间式](../summable/outer.md#结论)的可积二荷牛顿内尺度 $r$、任意宽二荷外纪录 $R\gg r$。$w$ 是远环带内任意真点或非负混合，$f$ 是固定非零光滑非负内磁窗，令 $\phi_i=v(i/r)/m_r$，其中 $m_r=r^3 b_r$，$v$ 非负光滑紧支。先取热力学极限。则 (1) 适用，$f$ 可以再乘常数使方差一。所需末图二点由[线性误差 (3)](../arrival/linear.md#结论)给出，$T$ 的高矩由单远端时间式给出，$B^{q_*}$ 的高矩由[末图无迹张量 (3)](../arrival/integral.md#结论)给出。允许先用一枚更大的磁窗覆盖测试和 $f$，因为外端到两窗的响应之比有界。上述证明可在充分大的偶周期图使用后依次取限。

特别 $N=3,4$ 时，任取固定非负光滑内磁窗 $g,h$，(2) 仍成立，其中 $B_i^{q_\tau}$ 与 $M_{\tau,i}$ 中的探针改成 $g,h$，主桥终点仍为 $f$。因此同时有
$$
 \sup_\tau\left|
      \sum_i\frac{v(i/r)}{m_r}B_i^{q_\tau}(g,h)
       -\alpha\int v(x)(G*g)(x)(G*h)(x)\,dx\right|
       \to0\qquad\text{于每个有限阶范数}.                           \tag{9}
$$
式中右侧 $g,h$ 用母窗，$G(x)=1/|x|$，$\alpha=1/\sqrt2$。

说明换终点的细节。令 $F=f+g+h$，对 $w\to F$ 用 (2)，将方差常数换回。按[零场后验符号 (5)](../tensor/second.md#三色和四色的后验符号)，任一未完前缀上
$$
       D_i(p;k,l)=B_i^{q_\tau}(k,l)
               -\mathbb E_{u,p}^{q_\tau} B_i^{q_*}(k,l)\ge0 ,
$$
其中 $u$ 为活动点，$p,k,l$ 任意非负，$\mathbb E_{u,p}^{q_\tau}$ 是在当前图续到 $p$ 的普通桥概率。$V_{q_\tau}(u,p)D_i(p;k,l)$ 按三枚窗正三线性，故
$$
      V_{q_\tau}(u,f) D_i(f;g,h)
                   \le V_{q_\tau}(u,F)D_i(F;F,F).
$$
对任意停时乘同一份未闭前缀质量，求和取期望，代价仅为 $V(w,F)/V(w,f)=O(1)$。已完时误差为零。令 $\sum_i\phi_i D_i(f;g,h)$ 首次超出固定正门槛时停止，即得上确界依概率趋零。其高矩用 $B_i^{q_\tau}(g,h)\le B_i^{q_\tau}(F,F)$，整条路径在两端窗下相差至多上述常数倍，再用 (1) 首行。末图的积分在各阶趋于 (9) 的常数，由同一末图无迹张量结论；条件平均用 Doob 即得 (9)。
