# Ising 精度余项的双流圈秩

沿用[逐边单调性](port-ising.md)的有限零场 Ising 图、二点核 $G$ 和 Bethe Hessian $P$。以下给出
$$
                            H=G-GPG
$$
的一个图形读数。由逐边单调性 $H\succeq0$，图形读数还给出各元素非负。最后说明非负外场和精度变化的关系。

## 双流恒等式

用普通非负整数流 $n=(n_e)$，记 $\partial n$ 为奇度点集，
$w_J(n)=\prod_e J_e^{n_e}/n_e!$，$Z=\sum_{\partial n=\varnothing}w_J(n)$。
令 $S(n)$ 是只保留满足 $n_e>0$ 的边的简单图，$k(n)$ 是其连通分量数，含孤点。记 $C_i(n)$ 为 $i$ 所在分量，
$$
          b(C)=|E(C)|-|V(C)|+1
$$
为连通图的圈秩。这里边数按简单图计算，忽略同边重数。则
$$
 \boxed{\quad
 H_{ij}=\frac1{Z^2}\sum_{\partial n=\{i\}\triangle\{j\}}
           2^{k(n)-|V|}\,w_{2J}(n)\, b(C_i(n)).
 \quad}                                                               \tag{1}
$$
同样可写成
$$
              H_{ij}= G_{ij}\,
                \mathbb E^{ij,\varnothing} b(C_i(n_1+n_2)),
$$
其中两流独立，第一份源为 $i,j$，第二份无源，$i=j$ 指两份无源。若 $G_{ij}=0$ 则直接取零。

### 一条边的奇性

令 $d_\alpha(v)$ 为与 $v$ 相接且 $\alpha_e$ 为奇数的边数。对 $e=vx$，将奇偶两类流权分开，有
$$
 \frac1Z\sum_{\partial\alpha=\{i\}\triangle\{v\}}
      w_J(\alpha)\mathbf1_{\{\alpha_e\text{ 为奇数}\}}
     =\frac{r_e}{1-r_e^2}\,(G_{ix}-r_e G_{iv}).
$$
确实按奇偶性展开后，边的偶权为 $\cosh J_e$，奇权为 $r_e\cosh J_e$，删去该边并交换 $x,v$ 两个源条件便解出此式。于是
$$
 (I-PG)_{vi}=\delta_{vi}
       +\frac1Z\sum_{\partial\alpha=\{i\}\triangle\{v\}}
               w_J(\alpha)(d_\alpha(v)-1).                             \tag{2}
$$
特别是 $I-PG$ 也逐项非负。$v=i$ 时常数项相消，$v\ne i$ 时 $d_\alpha(v)\ge1$。

### 合并两份流

把 (2) 乘上 $G_{jv}$ 并对 $v$ 求和。第二份流记为 $\beta$，固定总流 $n=\alpha+\beta$。若只要求 $\partial n=\{i\}\triangle\{j\}$，则 $i,j$ 在同一连通分量内，包括 $i=j$ 的约定。给每一边副本独立公平地分配到两份，乘以 $w_{2J}(n)$ 恰好得到双流权。$S(n)$ 的各边上，第一份的奇偶选择彼此独立公平。令第一份的源为 $i,v$，其概率是
$$
        2^{k(n)-|V|}\mathbf1_{\{v\in C_i(n)\}}.
$$
这是因为模二边界算子在每个分量上的像是全部偶集，各个原像等大。第二份的源随后自动为 $v,j$。

固定 $v\in C_i(n)$ 及上述源条件。若一条边在该分量内不是桥，用包含它的一条圈翻转奇偶，故它在第一份为奇数的概率恰为一半。若是桥，则第一份的奇偶由它是否分开 $i,v$ 决定。对桥的两个端点分别取作 $v$，恰有一次为奇。因此在条件期望 $\mathbb E[d_\alpha(v)\mid n,\partial\alpha=\{i\}\triangle\{v\}]$ 对 $v\in C_i(n)$ 求和时，每条边贡献一，得到 $|E(C_i(n))|$。再计入 (2) 中的 $-1$ 和 $\delta_{vi}$，恰为 $b(C_i(n))$。对于 $\delta_{vi}$ 的项，取第一份无源、第二份源为 $i,j$ 即给同一总流系数。证明了 (1)。

## 非负外场的逆协方差

现在对原图加入非负实外场 $h$，记符号协方差矩阵为 $C(h)$。令 $h'\ge h\ge0$ 逐点成立。则
$$
       C(h')^{-1}-C(h)^{-1}
             \succeq\operatorname{diag}_i
                       (\sinh^2 h'_i-\sinh^2 h_i).
$$
确实以同一个额外鬼点接入 $h$ 或 $h'$。给定鬼点后条件均值是鬼点符号乘固定向量，协方差为 $C(h)$ 或 $C(h')$。故扩充图精度在原点集上的主子矩阵正是相应的逆协方差。沿鬼点边逐条应用[精度增量 (1)](port-ising.md#边增量)即得。特别 $C(h)\preceq (G^{-1}+\operatorname{diag}_i\sinh^2 h_i)^{-1}$，此处 $G$ 仍指原图零场核。
