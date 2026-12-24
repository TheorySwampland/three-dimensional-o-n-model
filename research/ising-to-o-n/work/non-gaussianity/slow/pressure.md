# 从正实源的压强下界到任意长度的复多盘

**研究推导，待复核。** 有限球面铁磁或其矩极限，固定有限 $N\ge2$。实色 $X=\sqrt2s^1$。这里给[小相关磁窗](sample.md)一个不同的条件。额外输入是所有窗同时加一个正实场时的压强下界。对[重复的带](strip.md)由反射直接给出，$N=3,4$ 时对任意几何也可从同轴正关联取得。此时协方差本身的行和足够，不用平方根行和。

## 只要求一条正射线

在第 $n$ 张表上有 $k=k_n$ 组非负磁窗，每组 $b$ 枚，$b$ 固定，记实变量为 $X_{i,a}$。允许同一组内的窗重叠，$k$ 可任意变化。各方差一致有界，$G$ 为全部变量的协方差阵。假定
$$
 \begin{aligned}
       &k^{-1}\sum_{i\ne j}\sum_{a,c}
                             G_{ia,jc}\longrightarrow0,\\
       &k^{-1}\left\{\tfrac12 t^2\mathbf1^\top G\mathbf1
                   -\log \mathbb E\exp\Big(t\sum_{i,a}X_{i,a}\Big)
                                              \right\}\longrightarrow0
                                  \qquad(t>0\ \text{固定}).
 \end{aligned}                                                       \tag{1}
$$
则对任意固定 $M<\infty$ 有
$$
   \boxed{\qquad
      \sup_{\max|z_{i,a}|\le M}
             \left|\mathbb E e^{\sum_{i,a} z_{i,a} X_{i,a}}\,
                 e^{-\frac12\sum_i z_i^\top G_{ii} z_i}\right|
                             \le \exp(o_M(k)).
           \qquad}                                                  \tag{2}
$$
这里 $G_{ii}$ 为第 $i$ 组的协方差块，$o_M(k)/k\to0$ 指 $n\to\infty$。在第二行假设下，即使不给第一行，(2) 把二次型换成 $z^\top G z$ 也成立，只须 $\mathbf1^\top G\mathbf1\lesssim k$。**不要求**任意大的固定多盘都无零点。

### 实轴的夹逼

写
$$
      P(z)=\mathbb E e^{z^\top X},\qquad
      F(z)=P(z)e^{-z^\top G z/2}.
$$
所有实非负向量 $v$ 上，$\frac12v^\top Gv-\log P(v)$ 随各坐标递增。事实上沿非负磁窗 $H$ 加场，在任一非负窗 $w$ 的磁化有
$$
       \frac{\mathbb E[X_w e^{X_H}]}{\mathbb E e^{X_H}}
                                      \le \mathbb E X_w X_H .
$$
这是[一根弱磁腿的交错](../traceaxis/tilt.md#与普通源相同的交错)在实轴上的上界。只用该页 (3) 的交错及各根非负，不用其对条件角图的 (4)。取 $H$ 为各窗的 $v$ 组合即证。故由 (1)，在 $0\le v\le M\mathbf1$ 有
$$
                      -o_M(k)\le\log F(v)\le0.                   \tag{3}
$$
对复参数还有全局上界
$$
              \log|F(z)|\le C k \|z\|_\infty^2 .                 \tag{4}
$$
确实取实部以后，展开磁源可用各系数绝对值支配，因同轴实色矩非负。然后用 (3) 的右侧和协方差逐项非负。

### 移入开右半平面

断言在任一 $\epsilon>0$ 下，有
$$
         \sup_{\Re z_{i,a}\ge\epsilon,\ \|z\|_\infty\le M}
                                    k^{-1}\log|F(z)|\to0 .          \tag{5}
$$
只需看 $M>\epsilon$。对任一可能的违例列写 $z=p+\mathrm i q$，其中 $p,q$ 实，$p\ge\epsilon\mathbf1$。考虑一个复变量
$$
             w\longmapsto k^{-1}\log F(p+wq)
                      \qquad (|\Re w|<\epsilon/(2M)).
$$
所有磁源的实部非负，系数严格正于原窗并集。由[球面实场的锥管](../../continuity/cone-source.md#实铁磁图)，该带内无零点，取对数使其在零点为实。窗外可先加小正场再作 Hurwitz，热力学矩极限也一样，因实点配分严格正。不出现的方向可以略去。实部在紧集上一致有上界，零点值趋零，故是正规族。例如在紧圆盘上用实部上界及中心值控制，再沿有限条重叠圆盘传递即可。由 (3) 在实区间上极限为零，因此任何局部一致极限恒零。取 $w=\mathrm i$ 即得 (5)。全体实部为负的一侧由同时换号得到。

### 穿过中间的竖带

给任一复表 $z$，$\|z\|_\infty\le M$，取 $B=M+1$，用次调和函数
$$
            u(w)=k^{-1}\log|F(z+w\mathbf1)|,\qquad |\Re w|\le B .
$$
由 (5)，任意固定 $T$ 时，竖边 $\Re w=\pm B,\ |\Im w|\le T$ 上一致至多 $o_{M,T}(1)$。横边 $\Im w=\pm T$ 仅用 (4)，至多 $C_M(1+T^2)$。取 $\lambda=\pi/(4B)$，正调和函数
$$
             \sqrt2\,\frac{\cos(\lambda\Re w)
                                      \cosh(\lambda\Im w)}{\cosh(\lambda T)}
$$
在两条横边上至少一。故 $u(0)\le o_{M,T}(1)+C'_M(1+T^2)e^{-\lambda T}$，再令 $T\to\infty$。去掉组间二次项只损失 (1) 第一行乘 $C_M k$，证明 (2)。

## 每组一个中心化读数

假设各组 $G_{ii}$ 都一致趋于同一个 $b\times b$ 矩阵 $\Sigma$，也允许给组分别指定有界矩阵 $\Sigma_i$ 并有 $\max_i\|G_{ii}-\Sigma_i\|\to0$。取每组的 $D_i$ 为有界次数、有界系数的多项式，或有界个数、有界频率与系数的复指数之和，关于相应高斯 $N(0,\Sigma_i)$ 的平均为零。任意给定 $\eta>0$，充分大的 $n$ 上有
$$
      \boxed{\qquad\left|\mathbb E\prod_i D_i(X_i)\right|
                                       \le \eta^k .\qquad}          \tag{6}
$$
先把 (2) 中各 $G_{ii}$ 换成 $\Sigma_i$，费用 $o_M(k)$。在该处整函数上逐组作用 $D_i(\partial_{z_i})$ 或相应频率的求值泛函，但每次先乘回本组 $e^{z_i^\top\Sigma_i z_i/2}$。中心化表示这份泛函在常数上为零。多项式情形的正阶偏导系数只依赖给定上界。复指数情形可对各次求值减去零点值，再乘相应的高斯特征函数。由 Cauchy 幂级数，每次在半径 $M$ 的多盘上付 $C/M$，$M$ 固定充分大即可。这一估计允许 $D_i$ 为余弦、正弦和常数项的实组合。

## 两个直接输入

* 对任意几何的 $N=3,4$ 零场球面铁磁，若各组 $X_i$ 的同权和的配分在每个固定实点一致趋于相应高斯值，且有 (1) 第一行，则有 (1) 第二行。事实上按[分块振幅的格条件和角度比较](../../os/vector/cluster.md#振幅单调差与正链权)，正磁源的指数期望在组间超乘。先给定振幅，同向实场可以临时连向共同的固定正方向，角度 Ginibre 或 Griffiths 给超乘。各组的指数条件期望随该块的各处振幅递增，再用 FKG。二分量的单一角图亦成立。由此总压强至少为各组压强之和，上界由整份高斯值给出。
* 对任意固定 $N\ge2$，若各组恰是同一份带内窗及其镜射版交替排列，总数 $k$ 为偶数，也只需同一组的实轴高斯逼近及 (1) 第一行。记同一带内全部窗加上 $t$ 场后的传递为 $K$，真空单位向量为 $\mathbf1$。则
  $$
      \left\langle\mathbf1,(K^*K)^{k/2}\mathbf1\right\rangle
          \ge\left\langle\mathbf1,K^*K\mathbf1\right\rangle^{k/2}
          \ge\left\langle\mathbf1,K\mathbf1\right\rangle^k .
  $$
  前者用谱定理及 Jensen，后者用 Cauchy，左边正是总压强取指数。故 (1) 第二行从下侧也成立。
