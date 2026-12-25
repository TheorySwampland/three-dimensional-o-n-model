# 整张平面上的振幅记录与单源密度

研究推导，待复核。将[有限窗的振幅估计](observe.md)改成不需要指定最大观察尺度的版本。两处改动是让混合项中的递减因子始终来自距原点较远的一端，及让递增因子的截断阈值随观察点到两端的距离增长。在单源估计中再让两色使用不同阶的矩。

## 结果

三维最近邻零场铁磁 XY，取 $0<\beta\le\beta_c$ 的全格自由态。写 $d(a,b)=2+|a-b|_\infty$，$r_i=d(i,0)$，取 $1<p<3/2$ 满足[闭温带的严格幂](endpoint.md#结论)，即普通点积 $G(a,b)\le C d(a,b)^{-p}$。固定 $0<\alpha<(p-1)/4$，
$$
       H_{ab}=d(a,b)^{-p+\alpha}.
$$
令 $e_i\in[0,1]$，观察
$$
          W_i=e_i(X_i^2-Y_i^2)+Z_i,\qquad i\in\mathbb Z^3 ,
$$
$Z_i$ 是独立于自旋的独立标准实高斯。$e_i=0$ 的坐标可省略。用 $\mathbb E$ 表示真实联合律的期望，$P$ 是真空的记录律。设
$$
       \sup_z\sum_i e_i^2(\log r_i)d(i,z)^{-2p+6\alpha}
                                    \le \epsilon^2 .                 \tag{1}
$$
对每个固定 $1\le k<\infty$，只要 $\epsilon>0$ 足够小，以下同时成立，常数可依赖 $k,\alpha,p$ 及原点积的上界常数。

* 记 $L_{ab}=\mathbb E[X_aX_b\mid W], M_{ab}=\mathbb E[Y_aY_b\mid W]$。则对任意点对，
    $$
    \boxed{\quad
          \|L_{ab}\|_k+\|M_{ab}\|_k\le C_k H_{ab},\qquad
          \operatorname{Var}_P(L_{ab})
             \le C\sum_i e_i^2 H_{ai}^2H_{bi}^2 .
          \quad}                                                    \tag{2}
    $$
  这里的 $k$ 阶矩界和方差界也适用于任意有限削弱图的自由态。
* 若 $\beta_\chi\le\beta\le\beta_c$，以 $\eta_a^X,\eta_a^Y$ 记[单轴上的两个单源](line.md)。在这两律下也作同样的独立噪声观测。它们的记录律和 $P$ **两两等价**。相对于 $P$ 的密度 $D_a^X,D_a^Y$ 满足
    $$
    \boxed{\quad
      \|D_a^X\|_k+\|D_a^Y\|_k\le C_k,\qquad
      \operatorname{Var}_P(D_a^X)
                       \le C\sum_i e_i^2 H_{ai}^2 .
          \quad}                                                    \tag{3}
    $$
  特别地，只观察 $Q_R$ 外的位置时，密度趋于一，方差上界的求和只用 $Q_R$ 外的项。

例如在整个坐标面上可取 $e_i=\epsilon'/\sqrt{\log r_i}$，因为 $2p-6\alpha>2$。若根在离面至少 $l\ge1$ 的位置，(3) 的方差至多 $C(\epsilon')^2 l^{2-2p+2\alpha}$。全平面的等价性也允许在任意有限组位置增大观测强度，理由见末节。它没有将整面观测改为无噪声数据。

## 只用一种混合方向

先对任意有限组记录证明，不要求外腿属于记录点集。把外腿及所有记录位置放在一个有限点集 $V$。令 $e_i=0$ 于不观察的位置。按[旋转与次序](observe.md#旋转与次序)，$L$ 逐坐标递增，$M$ 逐坐标递减，$W$ 的律正关联，而 $W\mapsto-W$ 交换两色。对每个 $L=L_{ab}$，
$$
            0\le \partial_i L\le 2e_i L .                          \tag{4}
$$
上界用 $\partial_i L=e_i\operatorname{Cov}(X_aX_b,X_i^2-Y_i^2\mid W)$，先给定所有振幅后 $X_a X_b$ 的条件期望非负。

同时转动所有角，用 $X_aY_b F(W)$ 作分部积分，其中 $F$ 是有界 Lipschitz 函数。得到
$$
  \begin{aligned}
    \mathbb E[(L_{ab}-M_{ab})F]
          &=4\sum_i e_i\mathbb E[T_{ab,i}\partial_i F],\\
           0\le T_{ab,i}
          &=\mathbb E[X_aY_b X_iY_i\mid W]\le L_{ai} M_{bi}.
  \end{aligned}                                                       \tag{5}
$$
末步仍是给定记录后对振幅用 FKG。与所引证明的区别是只取混合项的一半，所以可指定哪一端用递减因子。下文重复使用该文的[高斯分部 (5)](observe.md#旋转与次序)，在 $0\le f\le1$、$\mathbb E f\le C_q P_0$ 时，对确定性向量 $w$ 有
$$
             \mathbb E[w\cdot\nabla f(W)]
                  \le C'_q \|w\|_2 P_0\sqrt{\log(2/P_0)} .         \tag{6}
$$

## 两个有限端点

固定 $q>\max(k,4,1+6/\alpha)$，以下用常数 $C$ 时允许依赖 $q$。考虑
$$
           S=\sup_{a,b\in V,\,\lambda>0}
                \lambda^q\Pr\{L_{ab}>\lambda H_{ab}\}.
$$
把所有 $e_i$ 先同乘 $u\in[0,1]$，(1) 保持。$S$ 关于 $u$ 连续。事实上在固定自旋和高斯的共同空间中，对每个点对有逐样本连续性，所有比值都有限且一致有界，界在这一步可以依赖 $V$。对任意有这种收敛的非负变量列，尾的此种上确界连续，因为对任意 $\delta>0$，可将阈值降低 $\delta$ 后再加变量差超过 $\delta$ 的概率作上界，反向同理。最后令 $\delta\to0$。

固定充分大的 $K$，在 $u=0$ 有 $S<K^q$。假设某个 $u$ 上 $S=K^q$。仍用 $e_i$ 表示当时的系数。取 $a,b,\lambda$ 使
$$
       P_0=\Pr\{l>\lambda\},\qquad l=L_{ab}/H_{ab},
                   \qquad \lambda^q P_0\ge K^q/2 .
$$
令 $r=d(a,b)$。交换两端使 $r_b\ge r/2$。由 $L\le1$，
$$
             K/2\le\lambda\le r^{p-\alpha},\qquad
                    \log(2/P_0)\le C\log r .
$$
以 $f$ 表示 $l$ 的截断，在 $\lambda/2$ 以下为零，在 $\lambda$ 以上为一，中间线性。令 $A=\{l>\lambda/2\}$，则
$$
        \Pr(A)\le 2^{q+1}P_0,\qquad
                     0\le\partial_i f\le 4e_i\mathbf1_A .
                                                                    \tag{7}
$$
末项用 (4)。

置 $d_i=\min(d(a,i),d(b,i))$。用 $B$ 表示一个逐坐标递减的 $[0,1]$ 截断，在每个 $i$ 都有 $L_{ai}/H_{ai}\le C_1\lambda d_i^\alpha$ 时等于一，任一处超过 $2 C_1\lambda d_i^\alpha$ 时等于零。用各处的线性过渡乘起来即可。由 $S=K^q$，
$$
       \Pr(B<1)\le 2P_0 C_1^{-q}\sum_i d_i^{-q\alpha}
                                      \le P_0/4
$$
只须 $C_1$ 充分大。两中心的距离负幂在这里可直接放到整个三维。取 $F=f B$，因 $M_{ab}$ 与 $f$ 的次序相反，
$$
  \mathbb E[(L_{ab}-M_{ab})F]/H_{ab}
                \ge 3\lambda P_0/4-C2^{q+1}P_0\ge\lambda P_0/2
                                                                    \tag{8}
$$
只须预先把 $K$ 取足够大。由 (5)，上界只要算 $B\partial_i f$，可舍去含 $\partial_i B$ 的非正项。

对 $r_i\le r^{\alpha/6}$ 的位置，直接用 $L_{ai}\le1$ 和 (7)。由于 $\mathbf1_A$ 递增，
$$
      \mathbb E[M_{bi}\mathbf1_A]\le \tfrac12 G(b,i)\Pr(A)
                                      \le C r^{-p} P_0 .
$$
确实 $r_b\ge r/2$，所以 $d(b,i)\ge c r$，对有界 $r$ 可调常数。这部分对 (8) 左端的上界为
$$
      C P_0 r^{-\alpha}\sum_{r_i\le r^{\alpha/6}}e_i^2
                         \le C P_0 \epsilon^2 r^{-\alpha/2} .         \tag{9}
$$

其余点先看 $M_{bi}/H_{bi}\le d_i^\alpha$ 的项。在 $B>0$ 时，
$$
       e_i T_{ab,i}/H_{ab}
               \le C\lambda e_i d_i^{-p+3\alpha}.
$$
用了 $d(a,i)d(b,i)/r\ge d_i/2$。将 $B$ 和这次的限制都放开后，用 (6)，这部分的上界为
$$
     C\lambda \left(\sum_{r_i>r^{\alpha/6}}
                   e_i^2 d_i^{-2p+6\alpha}\right)^{1/2}
                             P_0\sqrt{\log(2/P_0)}
                          \le C\lambda\epsilon P_0 .                \tag{10}
$$
对每个点剩下的异常项，由交换两色和 $S=K^q$，
$$
   \mathbb E[M_{bi}\mathbf1_{\{M_{bi}>H_{bi}d_i^\alpha\}}]
                   \le C K^q H_{bi}d_i^{-\alpha(q-1)} .
$$
在该期望内再加入 $\mathbf1_A$ 时，右端可乘 $\Pr(A)$，因为被积量随 $W$ 递减。对另一色仍用 $B$ 给的确定性截断。因此由 (7)，异常部分的上界为
$$
   C\lambda K^q P_0 \sum_i e_i^2
                     d_i^{-p+2\alpha-\alpha(q-1)}
                       \le C\lambda K^q P_0\epsilon^2 .             \tag{11}
$$
先选 $K$ 再选 $\epsilon$，(9) 至 (11) 的和与 (8) 矛盾。由连续性得 $S\le K^q$，尾积分给出 (2) 的矩界。任意固定的更高阶都可以用同一证明，只需相应减小 $\epsilon$。

## 单源密度

先将远腿放在 $b$，与 $V$ 不交，写 $g=G(0,b)$，令
$$
              l_a=L_{ab}/g,\qquad n_a=M_{ab}/g,\qquad a\in V .
$$
对每个固定 $V$，取 $b$ 充分远，使所有 $\mathbb E l_a=\mathbb E n_a\le1$。仍有 (4)、(5)，其中 $T_{ab,i}/g\le L_{ai} n_i$。对这套点对要证明
$$
               S'=\sup_{a\in V,\,\lambda>0}
                        \lambda^q\Pr(l_a>\lambda)\le K^q ,
$$
$K$ 可另取充分大。先用上节使有限端的 $L_{ai}/H_{ai}$ 具有一致的 $2q$ 阶矩界。仍用 $u\in[0,1]$ 的连续性，若 $S'=K^q$，取 $a,\lambda$ 和 $P_0=\Pr(l_a>\lambda)$ 满足 $\lambda^q P_0\ge K^q/2$，所以 $\lambda\ge K/2$。用 $l_a$ 定义同一个 $f,A$，(7) 不变。

这一次取 $d_i=d(a,i)$，截断 $B$ 在所有 $L_{ai}\le C_1\sqrt\lambda\,d_i^\alpha H_{ai}$ 时为一，任一次超过两倍时为零。由有限端的 $2q$ 阶矩界，
$$
               \Pr(B<1)\le C C_1^{-2q}\lambda^{-q}
                                  \sum_i d_i^{-2q\alpha}\le P_0/4 .
$$
故 (8) 对 $l_a,n_a$ 的差仍然成立。照 (10)、(11) 的顺序处理 $n_i\le d_i^\alpha$ 和其余事件。这次不用分开靠近原点的位置，得到
$$
       \lambda P_0/2
            \le C\sqrt\lambda\,P_0
                    \left(\epsilon\sqrt{\log(2/P_0)}+K^q\epsilon^2\right).
$$
因为 $\log(2/P_0)\le C_q\log(2+\lambda)$，仍矛盾。$V$ 有限时，按[一端在无穷远](observe.md#一端在无穷远)送远腿，有限窗上的单源密度即 $2 L_{ab}/G(a,b)$ 的极限。用 Fatou 得到 (3) 的矩界。

## 多加一份独立噪声

最后证明两条方差界。先把 $\epsilon$ 再减小，使得用 $\sqrt2 e_i$ 记录 $W'$ 时，所有需要的四阶矩都成立。可将原来的 $W$ 耦合成
$$
                    W=(W'+Z')/\sqrt2 ,
$$
其中 $Z'$ 是另一份独立标准高斯。取 $F(W)=L_{ab}(W)-G(a,b)/2$，令 $\widetilde F(W')=\mathbb E[F(W)\mid W']$。则
$$
  \mathbb E|\nabla\widetilde F(W')|^2
            =\sum_i\mathbb E\big|\mathbb E[F(W)Z'_i\mid W']\big|^2
            \le\mathbb E F^2 .
$$
这是对 $Z'$ 用高斯分部与 Bessel 不等式。对 $W'$ 用 (5)，左端为 $\mathbb E[(L_{ab}-M_{ab})F]$，按正关联至少是 $\operatorname{Var}L_{ab}$。右端用刚才的梯度界，对 $T'_{ab,i}$ 用 (5) 及两色四阶矩，得到
$$
    \operatorname{Var}L_{ab}
       \le C\left(\sum_i e_i^2 H_{ai}^2 H_{bi}^2\right)^{1/2}
                                      (\operatorname{Var}L_{ab})^{1/2}.
$$
对单源先用 $l_a,n_a$ 及 $T_{ab,i}/g$，所需两色四阶矩已经一致得到，再送 $b$ 趋远即得 (3) 的方差。

增加有限记录窗时，各条件核和相应密度都是非负鞅。用上述至少二阶的界得到一致可积性，即得全部记录上的结论。在只取 $Q_R$ 外记录时重复证明，(1) 保证 (3) 的方差上界趋零。故三律在这些尾上的总变差趋零。又因给定任意有限窗外记录后，窗内律与有限维 Lebesgue 测度等价，这是独立高斯噪声直接给出的。对于某一律的零集，将截面按窗内 Lebesgue 测度积分，截面测度为正的窗外记录在该律下是零集。在另一律下的概率至多为刚才的总变差，送窗趋大即得两律等价。

特别，只要去掉某个有限窗后 (1) 成立，仍有三律等价。例如平面上 $e_i=o((\log r_i)^{-1/2})$ 时，尾上 (1) 对每个 $\epsilon$ 成立。取固定大常数而恰为对数平方根倒数的情形尚未处理。
