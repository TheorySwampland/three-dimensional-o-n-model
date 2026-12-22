# 把条件方差集中传到任意弱的外腿

**研究推导，待复核。** 取[两种染色](color.md)的有限球面图列及分块，$1\le d,e\le2$。$\mu$ 表原振幅 $r$ 的律，$R_A\mu,R_B\mu$ 分别用 $A,B$ 块内从 $w$ 到非负窗 $f$ 的实际二点作概率倾斜。单实方向磁窗记为 $M=X_f$，$X$ 在所用块内，球面方差归一为一。记
$$
           V(r)=\langle M^2\rangle_{d,r},\qquad
           \Delta=1-\langle M^4\rangle_{N,q}/3 .
$$
允许图、非负权、$w$ 和 $q$ 均变化，$V_N(w,f;q)$ 只需严格正。则
$$
  \boxed{\quad
   \Delta\to0,\quad \mathbb E_\mu(V-1)^2\to0
      \quad\Longrightarrow\quad
   \|V-1\|_{p,R_A\mu}+\|V-1\|_{p,R_B\mu}\to0
                               \qquad(1\le p<\infty).
       \quad}                                                       \tag{1}
$$
更精确地，令 $\mathcal E=\operatorname{Var}_{\mu}V+\Delta$。在每张图上，
$$
 \boxed{\begin{aligned}
     0\le\mathbb E_\mu[(R_A-1)V]&\le 16\sqrt{2\mathcal E},\\
     0\le\mathbb E_\mu[(1-R_B)V]&\le\sqrt{\Delta}.
 \end{aligned}}                                                     \tag{2}
$$
这是条件命题。第二个前提是**无倾斜**时的平面或单轴条件方差集中。下文不从 $\Delta$ 单独推出该前提。

## 与普通源相同的交错

对给定振幅的 $A$ 块，取 $s=t^2/2$，置
$$
 P(s)=\langle e^{tM}\rangle_{d,r},\qquad
 Q(s)=\frac{\langle X_w e^{tM}\rangle_{d,r}}
                     {t\langle X_w M\rangle_{d,r}} .
$$
$Q$ 只在 $R_A>0$ 处使用，原点连续延拓。它们均为常数项一、系数非负的整函数。按[单标签的两侧交错 (4)](../../large-charge/uniformtilt.md#保留两侧的交错)有
$$
    P(s)=e^{a s}\prod_j(1+\lambda_j s),\qquad
    Q(s)=e^{a s}\prod_j(1+\mu_j s),\quad
       \lambda_j\ge\mu_j\ge\lambda_{j+1}\ge0,\quad
       a+\sum_j\lambda_j=V .                                        \tag{3}
$$
对一般球面的同一方向 $X$ 亦成立，由[任意分量稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。实方向插入是正负各半，单变量限制后亦可直接用实方向对数导数。对条件 Ising 使用[单点谱表示](../../lee/response.md#单点谱表示)中的实源稳定逼近。零耦合或零窗坐标先正则化再取极限。

说明 (3) 在取极限时同一指数的含义。有限逼近式上两个源产品的降序根参数交错，且都由 $P$ 的一次系数控制。若 $V$ 有界，取各固定根参数及总和的共同极限，尾部对数中的二次误差受尾部最大参数乘总和控制。两表去掉相同数目的首项后，尾和相差至多第一枚未删参数。故两份对数中逃向零参数的线性项恰为同一个 $a\ge0$，其它项就是所写无穷乘积。该论证也说明在任意确定性 $V$ 上界下，这些整函数对有共同的紧包络，极限仍满足 (3)。

对所有实 $t\ge0$ 还有一个只在**条件块**使用的限制，
$$
                t\,Q(t^2/2)/P(t^2/2)\quad\text{随 }t\text{ 不减}.    \tag{4}
$$
这是加同向实场后的单点磁化除以零场的 $\langle X_w M\rangle$，Ising 用 Griffiths，圆周用同向 Ginibre，在垂直于实方向的反射下奇部为零。等价地把正场用一枚共同方向的额外点表示，两个观测改成各自至该点的点积。这里没有对任意球面模型调用同向场单调性。

## 最大根不能独自承担全部损失

更具体地，按[单点谱表示](../../lee/response.md#单点谱表示)有
$$
               Q(s)/P(s)=\int\frac{d\pi(y)}{1+s y},
       \qquad \pi\ \text{是支于 }\{0,\lambda_1,\lambda_2,\ldots\}
                                        \text{ 的概率}.
$$
在 (3) 的有限逼近中这也直接来自交错及部分分式，公共根可约去，非负常数项对应 $y=0$。若 $\lambda_1>0$，在 $s=3/\lambda_1$ 对 (4) 取 $t$ 导数，得
$$
            0\le\int\frac{1-sy}{(1+sy)^2}\,d\pi(y)
                  \le1-\tfrac98\pi(\{\lambda_1\}).
$$
其余位置的 $y$ 至多为 $\lambda_2$。因而对任意 $s>0$，置 $L_s=(\log P)'(s)$，有
$$
 \begin{aligned}
        V-Q'(0)&=\int y\,d\pi(y)
             \le\tfrac89\lambda_1+\tfrac19\lambda_2
             \le\tfrac89(\lambda_1+\lambda_2)\\
               &\le\tfrac89\left(V-L_s+2/s\right),\\
             V-L_s&=\sum_i\frac{s\lambda_i^2}{1+s\lambda_i}
                              \le s\sum_i\lambda_i^2 .
 \end{aligned}                                                       \tag{5}
$$
若最大根参数为零，(5) 平凡。第一行的常数严格小于一正是所需之处。单靠交错，$P$ 仍可能比 $Q$ 多出一枚孤立的大根参数。

## 同向与反向倾斜

在给定 $r$ 后的模型，$L_s=\langle M\rangle_{t f}/t$ 随 $r$ 逐点递增。确实磁窗显式的半径、正同向场和每条铁磁耦合同时不减，条件 Ising 和圆周分别用上节的同向比较。$\rho_q$ 满足 FKG，$R_A$ 亦递增。比较 (3) 的前两阶系数即知
$$
      \mathbb E_\mu\sum_i\lambda_i^2
           =\mathbb E_\mu\left[V^2-\tfrac13\langle M^4\rangle_{d,r}\right]
           = \mathcal E,\qquad
      \mathbb E_\mu R_A L_s\ge \mathbb E_\mu L_s\ge1-s\mathcal E .
$$
而在全图使用 (3) 有
$$
      \mathbb E_\mu R_A Q'(0)
         =\frac{\langle X_w M^3\rangle_{N,q}}{3V_N(w,f;q)}
                              \in[1-\sqrt{\Delta},1].
$$
这是因全图的 $\lambda$ 平方和为 $\Delta$，根参数总和损失至多全图首根参数。于是若 $b=\mathbb E_\mu R_A V-1$，按 $R_A$ 积分 (5) 给
$$
               0\le b\le \tfrac89(b+s\mathcal E+2/s).
$$
取 $s=\sqrt{2/\mathcal E}$ 即得 (2) 首行。$\mathcal E=0$ 时送 $s\to\infty$。对反向倾斜，取 $Y$ 为 $B$ 块中的单实轴。由给定振幅后的条件独立和共同旋转，
$$
 \mathbb E_\mu R_B V
     =\frac{\langle Y_w Y_f X_f^2\rangle_{N,q}}{V_N(w,f;q)}
     =\frac{\langle X_w M^3\rangle_{N,q}}{3V_N(w,f;q)} .
$$
这证明 (2) 第二行。

由正关联，$\mathbb E_\mu R_A(1-V)_+$ 和 $\mathbb E_\mu R_B(V-1)_+$ 均至多 $\sqrt{\operatorname{Var}V}$。故两个倾斜下的绝对一阶误差均为 $O(\sqrt{\mathcal E})$。对高阶，反向用 FKG 将 $\mathbb E_\mu R_B V^j$ 放回无倾斜值，再用条件 Jensen。同向用条件块的同轴单项式正关联，得
$$
    \mathbb E_\mu R_A V^j
      \le \frac{\langle X_w M^{2j+1}\rangle_{N,q}}{V_N(w,f;q)}
      \le (2j+1)!! .
$$
第一步在条件块上用 $V^j\le\langle M^{2j}\rangle$ 后作同轴比较，Ising 用 Griffiths，圆周把实轴乘积按余弦字符展开。末步用整个球面图的 (3)。插值即得 (1)，这里所有实源比较都保留原来的弱腿。

## 任意前缀的普通双窗

在真实 $w\to f$ 桥下，对任意 $0\le k,l\le C f$，原图及其剩余图分别按 $q,q_\tau$ 读球面普通二点。由 (1)，
$$
    \boxed{\quad
     \left\|\sup_\tau |V_N(k,l;q_\tau)-V_N(k,l;q)|\right\|_p
                                       \to0\qquad(1\le p<\infty).
          \quad}                                                    \tag{6}
$$
这里 $k,l$ 可随图改变，但在应用上确界以前固定。证明先令 $P_0(r)=V_d(k,l;r)$，则 $P_0$ 和 $C^2 V-P_0$ 都递增。由 FKG，
$\operatorname{Var}_\mu P_0\le C^4\operatorname{Var}_\mu V$。两种倾斜下均值的偏移绝对值至多为 $C^2|\mathbb E_\mu[(R_A-1)V]|$ 或相应 $R_B$ 的量。同向倾斜时负偏差由无倾斜者支付，反向时正偏差由无倾斜者支付，再用均值及高矩得两边所有阶的集中。按[两种染色的最大界 (6)](color.md#上下界与最大误差)即得 (6)。亦可在原桥上进一步乘任意有界可测权，保持未再归一的绝对误差。

这给出固定双窗，尚不允许在前缀以后任意选窗再与确定性原值作差。特别地，要上控一枚标记加一根固定腿在每个空间位置的绝对误差和，仅有 (6) 不够。
