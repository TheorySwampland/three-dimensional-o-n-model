# 固定一根号之后只检验响应在厚环上的分散

研究推导，待复核。用[两份一阶预测 (3)](filter.md#降到一阶)的 $r,d,B$ 及同一 $4d$ 行和门槛。唯一的新输入为[条件 Bernoulli 比较](../../../ising-to-o-n/work/embedding/association/gate.md#条件-bernoulli-比较)。本页给出[一访超额](../approach/predict.md#只有普通行和的条件)的另一项充分条件，涉及**给定表的无场符号二点**，没有已读的壁方向。

## 带权的二范数

固定第一臂和一只胞 $D$。给定除 $X$ 外的全部坐标 $V$，记其实际律 $\lambda$。令 $t_i=|X_i|$ 含剩余长度，$\sigma_i=\operatorname{sign}X_i$。零长度处可独立加公平号。给定 $V$ 后各号的条件律为无场铁磁 Ising，边强 $\gamma_{ij}t_i t_j$，二点记为 $\Gamma^V$。对 $w=y,\Sigma_D$ 置
$$
      q_j^w=t_j\sum_v w_v t_v\Gamma^V_{jv},
                  \qquad E_\lambda q_j^w=\tfrac12K'_{jw}.
$$
令 $I=o+(Q_{4r}\setminus Q_{3r})$，$R_1(w)=\sum_{i\in I}q_i^w$，$R_2(w)=(\sum_{i\in I}(q_i^w)^2)^{1/2}$。则有
$$
        \boxed{\quad P_D^{(1)}(w)\le C r^{-1/2} E_\lambda R_2(w).\quad}
                                                                    \tag{1}
$$

先在预测中补给全部 $V$。固定 $V$，由符号 Markov 性，预测 $X_w$ 的一阶范数在完整 $3r$ 壁不超过任一完整 $l$ 壁，$3r+2\le l\le4r-1$。再上估为后者二阶范数。逐点给 $l$ 壁号，前缀任意。新点 $i$ 的号从负改正，$X_w$ 条件均值的半差非负且至多
$$
    \sum_v w_v t_v\Gamma^{V,\text{删前缀}}_{iv}
          \le \sum_v w_v t_v\Gamma^V_{iv}.
$$
首项用所引实场比较，将前缀产生的共同实场撤去，剩下新号的两个相反边界，补回该号即为所写二点。第二步用无场 Griffiths。故平方鞅增量的条件均值至多为末项平方。为保留新点的实际长度，对 $v\ne i$ 用单点 Simon 割
$$
       \Gamma^V_{iv}\le
         \sum_{j\sim i} \gamma_{ij}t_i t_j\Gamma^V_{jv}.
$$
也可由无场号的高温展开，在 $i$ 处删除一条奇源入射边，余下的配分及二点以全图上盖。各 $w$ 的支撑均不碰当前壁。因而增量平方至多 $C\sum_{j\sim i}(q_j^w)^2$。计算鞅平方和，在 $l$ 上平均，每个 $j$ 只付固定次。开平方后再对 $V$ 求平均得 (1)。这里不能把 $E_\lambda$ 放进二范数内。

记
$$
             \rho_D(w)=\frac{E_\lambda R_2(w)}{E_\lambda R_1(w)}
$$
分母为零时取零。若以 $R_1(w)$ 改权振幅，再在 $I$ 中按 $q^w/R_1(w)$ 各抽两个独立位置，则 $\rho_D(w)$ 正是先取该表下同点概率的平方根、再作改权平均。特别不要求远端信号在每一份振幅上都有共同正底。两侧
$$
          E_\lambda R_1(y)\le\tfrac12\mathcal H_D,\qquad
          E_\lambda R_1(\Sigma_D)\le C r^3 C_* S .
$$
故以下任一固定 $\delta>0$ 的上盖即足够，
$$
        \boxed{\qquad
             \rho_D(y)\rho_D(\Sigma_D)\lesssim r^{-2-\delta}.
               \qquad}                                             \tag{2}
$$
也可以只按 $d\mu\sum_{D:\,D\cap G\ne\varnothing}\mathcal H_D$ 平均，分母上盖用 $C\theta S^2$。确实 (1) 给乘积至多 $C r^2 C_*S\mathcal H_D$ 乘这两个比值。代回[差分任意矩](filter.md#降到一阶)可先取 $2\epsilon<\delta$，再放大 $r$ 的幂。更弱地，(1) 中可以保留各层、任意固定次序的删前缀二点，每一份 $V$ 上的次序也可自选。

## 分散到什么程度

无需归一化的小位置集版本如下。记 $1\le m\le |I|$，令
$$
          T_m(w)=E_\lambda\max_{E\subset I,\ |E|\le m}
                                    \sum_{i\in E}q_i^w .
$$
对每一份表按 $q$ 非增排序得
$$
                    E_\lambda R_2(w)
                         \le \sum_{j=0}^{\lceil\log_2 |I|\rceil}
                                 2^{-j/2} T_{2^j}(w),              \tag{3}
$$
大于 $|I|$ 时取 $T_{|I|}$。确实从第 $2^j$ 项开始的至多 $2^j$ 项，逐项不超过前 $2^j$ 项的平均。尤其若
$$
     T_m(w)\lesssim r^{\eta_w}(m/r^3)^{b_w} U_w,
       \qquad U_y=\mathcal H_D,\quad U_{\Sigma_D}=C_*Sr^3 ,
$$
其中 $b_w>0$，则在
$$
       \sum_{w=y,\Sigma_D}
                \big(3\min(b_w,1/2)-\eta_w\big)>2
$$
时亦得所需结论，等号对数可由严格余量吸收。这个检验允许只在一端给出较强的估计。特别两端均有 $b_w>1/3$、$\eta_w$ 充分小就够。只控确定的 $E$ 不够，位置选择在观测 $V$ 以后。

有一个不靠额外假设的上界。对 $i\in I$，在 $i$ 周围半径 $r/8$ 至 $r/4$ 的每一层用条件符号 Simon 割，带上 $t_i$，越割边的外端保留其 $t_j$，内部二点和其余长度用一。得
$$
           q_i^w\le \frac C r\sum_{j\in o+Q_{5r}}q_j^w,\qquad
                        T_m(w)\le C\min(m/r,1)U_w .
$$
两种端均在所用割外。由此只得 $E_\lambda R_2(w)\lesssim r^{-1/2} U_w$。该估计不够 (2) 的用途。若在真实行上直接用[原格切口 (7)](pair.md#一个容许幂损失的检验)，额外的一次 $r^{-1}$ 来自参考态未冻二点。固定一根号后并没有这条同样的逐表上界。本页不对 (2) 作无条件断言。
