# 稀疏记录下的横向平方和与磁化幂界

**研究推导，待复核。** 固定整数 $N\ge4$，三维最近邻单位球面铁磁模型，逆温度在正紧区间。沿用[稀疏揭示](reveal.md)的偶周期图及条件记号。$X$ 为齐次正场 $h\in(0,1]$ 的方向，$Y,Z,W$ 为三根横轴，$M=\mu X_i$，$c=h\sum_j\mu(W_iW_j)^2$。令 $\ell=\log(2/h)$。

## 结论

在体极限记纵磁化为 $M_\beta(h)$，记 $a(h)=\nu_{\beta,h}(X_0^2-Y_0^2)$。若 $m_*(\beta)=0$，则
$$
 \boxed{\qquad
        M_\beta(h)\le C (h\ell^2)^{1/82},\qquad
                 a(h)\le C (h\ell^2)^{2/41}.
 \qquad}                                                            \tag{1}
$$
这把[原横向平方和估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)在这些分量数上的 $1/125$ 改进为任意小于 $1/82$ 的指数。在有限周期图上，核心估计为
$$
 \boxed{\begin{aligned}
 \frac hV\operatorname{Var}\sum_i Y_i^2 \le C\left[
    \frac{t+M^{2/3}c^{1/3}}{M^2}
        +\frac{c^{4/9}}{t M^{4/3}}
        +\frac{c\ell}{t^3 M^3}+h^2
          \right] ,
 \end{aligned}}                                                     \tag{2}
$$
其中 $2h\le t\le M$，$t\ell\le M$。常数只依赖 $N$ 和逆温范围。下面将 $M$ 与两枚测试腿的条件矩 $M_{ij}^S(a)$ 区分书写，后者总带下标。

## 辅助源与抽样

以概率 $p=h/t$ 独立抽取 $S$。在 (2) 的证明中记
$$
       a_S=h\mathbf1+t\mathbf1_S,\qquad
          a_{S,ij}=h\mathbf1+t\mathbf1_{S\cup\{i,j\}} .
$$
第一项 $\mathbf1$ 是全体点的常数列。真实场始终不动。在[方差式 (1)](sparse.md#任意辅助源下的方差)中取 $a_S$。对空集将该方差视为零。由
$\sum_i Y_i^2=p^{-1}\mathbb E_S\sum_{i\in S}Y_i^2$
和方差的凸性，得到
$$
 \frac hV\operatorname{Var}\sum_i Y_i^2
 \le \frac{4h}{p^2V}
            \mathbb E\sum_{i,j\in S}R_{ij}^S(a_S)
 \le \frac{C}V\mathbb E
       \bigg[t\sum_i R_{ii}^S(a_{S,ii})
               +h\sum_{i\ne j}R_{ij}^S(a_{S,ij})\bigg].             \tag{3}
$$
末步先将所求和的点强制加入记录。单点及两不同点的概率分别是 $p,p^2$。再用[补充记录式 (1)](reveal.md#两点以内的补充记录)仅在条件中撤去强制加入的点，辅助源保持。因而每个 $a_{S,ij}$ 在 $i$ 上仍至少为 $t$。后文即使将条件撤空，各矩仍按其定义取值。

写 $K=K^S$，$m_i=m_i^S=h\sum K_{ij}$，$P=\Pr(m_i<M/2)$。由[单侧六阶矩](reveal.md#下尾)，有
$$
                P\le C c/(t^3 M^4).                                  \tag{4}
$$
设 $i$ 满足 $m_i\ge M/2$ 时称为好点。以下先在好点使用稀疏记录，出现坏点时再退回全记录的比较。

## 两项抽样尾

若给定与 $S$ 独立的一组非负数 $b_k\le b$，则
$$
     \Pr_S\left(t\sum_{k\in S}b_k\ge 2h\sum_k b_k+t b u\right)
                        \le e^{-u} \qquad(u>0,\ b>0).
$$
这是对 $\sum_k\mathbf1_{\{k\in S\}} b_k/b$ 的指数矩用
$e^x-1\le(e-1)x$，$0\le x\le1$。因而在固定常数 $A$ 取充分大时，超过 $u=A\ell$ 的正部除以 $tb$ 后，任意预选的有限次矩都至多 $C h^{10}$。下面只需一、二次矩。

先在给定全部 $Y$ 的条件二点上使用，故被抽的数与 $S$ 独立。以 $b_k=K_{ik}^{\rm all}$、$b=1$，再给定 $S,Y_S$ 取期望。可找到与 $j$ 无关的 $D_i\ge0$，满足
$$
       (K a_{S,ij})_i\le C(m_i+t\ell)+D_i,\qquad
                         \mathbb E D_i^2\le C h^{10}.                \tag{5}
$$
强制加入 $i,j$ 只多 $2t$。只要 $i$ 好，首项至多 $C m_i$。

第二次保留全部 $Y$ 的条件。以下上标 $\rm all$ 在本段及下一段专指给定全部 $Y$。以
$$
           b_k=\mathbb E[Z_i W_i W_j Z_k\mid Y],\qquad
                              b=2 K_{ij}^{\rm all}.
$$
由[辅助源式 (2)](sparse.md#条件矩的基本关系)在单点源下的结论，$0\le b_k\le b$。当 $b=0$ 时把对应量取零。故有
$$
 H_{ij}^{\rm all}(a_{S,ij})\le
          3H_{ij}^{\rm all}(h\mathbf1)+C t K_{ij}^{\rm all}(\ell+D_{ij}'),
        \qquad
       D_{ij}'\ge0,\quad
                \mathbb E_S[D_{ij}'\mid Y]\le C h^{10}.
$$
若第一项较大，分母 $M_{ij}^{\rm all}(a_{S,ij})$ 只保留 $h\mathbf1$ 生成的部分。若第二项较大，分母用 $t H_{ij}^{\rm all}(a_{S,ij})$ 作下界。这给出
$$
      R_{ij}^{\rm all}(a_{S,ij})\le C R_{ij}^{\rm all}(h\mathbf1)
                                  + C K_{ij}^{\rm all}(\ell+D_{ij}').
                                                                        \tag{6}
$$
特别是末项在 $h\sum_j$ 下的平均为 $O(h^{10})$，因为 $h\sum_j K_{ij}^{\rm all}\le1$。

## 好点项与对角项

对任意条件记录有
$$
         M_{ij}^{S}(a_{S,ij})\ge M_{ij}^{S}(h\mathbf1)
                         \ge \tfrac12 m_i^3m_j .                      \tag{7}
$$
首个比较逐项。第二个比较用
$$
        mm^{\mathsf T}-M^S(h\mathbf1)\succeq0,\qquad
                         M_{ii}^{S}(h\mathbf1)\ge m_i^4.
$$
第一条可以按[部分记录的条件矩](sparse.md#条件矩的基本关系)的带符号场试验，把单个 $Z_i$ 测试改成 $h\sum_i Z_i$，再交换场与测试的角色。具体地，加场 $\eta b\cdot Z$，则 $\operatorname{Var}(h\sum_i Z_i)$ 由 $h^2\sum_{i,j}\langle W_iW_j\rangle$ 支配。在 $\eta=0$ 比较二次项得 $b^{\mathsf T}M^S(h\mathbf1)b\le (b\cdot m)^2$。第二条用[式 (3)](sparse.md#条件矩的基本关系)，再给定除 $X,W$ 外的全部坐标，用[圆周二次谐波下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)和 Jensen。对二阶主子式用 $1-\sqrt{1-x}\ge x/2$ 即得 (7)。

在 $i,j$ 均好时，按[条件矩上界](sparse.md#条件矩的基本关系) $H_{ij}^S(a)\le 2 (K a)_i K_{ij}$，再用 (5)、(7)，
$$
            R_{ij}^S(a_{S,ij})\le C(M^{-2}+M^{-4}D_i^2)K_{ij}^2 .
$$
由[条件泡图 (4)](reveal.md#下尾)、$h\sum_jK_{ij}^2\le1$、$M\ge2h$，(3) 中好点部分至多
$$
                    C M^{-2}(t+M^{2/3}c^{1/3})+C h^2 .
$$
坏点对角不用上述分母。在 $i=j$ 时 $t R_{ii}^S(a_{S,ii})\le H_{ii}^S(a_{S,ii})$，由 (5) 这部分对 (3) 的贡献至多 $C M P+C h^2$。

## 至少一个坏点的非对角项

由平方除以正数的联合凸性，在给定 $S,Y_S$ 后，
$$
 R_{ij}^S(a_{S,ij})\le
      \mathbb E[R_{ij}^{\rm all}(a_{S,ij})\mid S,Y_S].
$$
用 (6)。其中 $\ell K_{ij}^{\rm all}$ 按 $h/V$ 加权，在 $i$ 坏时对 $j$ 求和，在 $j$ 坏时对 $i$ 求和，贡献至多 $C\ell M P$。这里可以先把全记录恢复成稀疏记录，故坏点的行和真能用 $M/(2h)$。

对 $R_{ij}^{\rm all}(h\mathbf1)$，由[真实场读法 (3)](sparse.md#条件矩的基本关系)，再用同一凸性，细化成给定除 $X,W$ 以外的全部坐标后计算的比值。用帽号表示这份条件圆周图的读数，令
$$
 \widehat K_{ij}=\langle W_iW_j\rangle_{\rm circ},\quad
 \widehat m_i=\langle X_i\rangle_{\rm circ},\quad
 \widehat H_{ij}=\langle X_i W_i W_j\rangle_{\rm circ},\quad
 \widehat M_{ij}=\langle X_iX_j-W_iW_j\rangle_{\rm circ},\quad
 \widehat A_i=\widehat M_{ii}.
$$
于是应用[原转动估计第五式的乘积界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/rotation.md#二对二阶导数的系数)，
$$
    \frac{\widehat H_{ij}^2}{\widehat M_{ij}}
           \le\left(\frac{\widehat H_{ij}}{\widehat A_i}\right)^{5/9}
               \left(\frac{\widehat K_{ij}}{\widehat m_j}\right)^{1/3}
                    (\widehat K_{ij}^4)^{1/9}.
$$
对 $h V^{-1}\sum_{i,j}\mathbb E$，右侧三项括号内的积分依次为一、一、至多 $c$。在 $i$ 坏时首项括号内的积分降至 $P$，在 $j$ 坏时第二项括号内的积分降至 $P$。这是因为两个求和恒等式 $h\sum_j\widehat H_{ij}=\widehat A_i$ 和 $h\sum_i\widehat K_{ij}=\widehat m_j$ 在每一份条件图上都成立。Hölder 给这两部分的和至多 $2c^{1/9}P^{1/3}$。因此坏点的全部费用至多
$$
             C\big[c^{1/9} P^{1/3}+\ell M P+h^2\big].
$$
代入 (4) 即得有限图估计 (2)。

## 在磁化足够大的开集积分

取 $u=(h\ell^2)^{1/41}$，$t=u^5$。只需考虑充分小的 $h$。若 $M\ge u$，则 $2h\le t\le M$ 且 $t\ell\le M$。用[周期横向泡图](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)
$$
              c\le C\sqrt{hM}+M^2/(hV).
$$
在 (2) 乘 $M$ 后，先不计会随体积趋于无穷而消失的项，有
$$
 \begin{aligned}
       M\frac hV\operatorname{Var}\sum_iY_i^2
          &\le C\left[
           t/M+(h/M)^{1/6}
             +\frac{h^{2/9}}{t M^{1/9}}
             +\frac{h^{1/2}\ell}{t^3 M^{2}}
             + h^2\right]+o_V(1)
           \le C u^4+o_V(1).
 \end{aligned}
$$
最后一式逐项用 $M\ge u$ 和 $h\ell^2=u^{41}$。误差在每个正场紧区间一致。

由 $a_L(h)=1-N\mu Y_i^2$、平移不变及 $\operatorname{Var}\sum_i X_i\le VM/h$，协方差 Cauchy 给 $h|a_L'(h)|\le C u^2+o_V(1)$。在开集 $M_\beta(h)>u(h)$ 的每个紧子区间先在有限周期图积分，再取体极限。确实正场处磁化连续，且有限图磁化不减并逐点收敛，故此处 $M\ge u$ 对充分大的 $V$ 一致成立。对每个开分支内的 $h$，把积分下端送至分支左端 $b$。若 $b>0$，则 $a(b)\le M_\beta(b)^2=u(b)^2$。上界可用 (7) 前的矩阵比较在空记录下给出。若 $b=0$，用零磁化及局部收敛给 $a(0)=0$。由于 $u$ 在所取小场区间不减，且 $\int_0^h u(s)^2\,ds/s\le C u(h)^2$，总有 $a(h)\le C u(h)^2$。不在该开集内也有 $a(h)\le M_\beta(h)^2\le u(h)^2$。最后由同点谐波下界 $M_\beta(h)^4\le a(h)$ 即得 (1)。
