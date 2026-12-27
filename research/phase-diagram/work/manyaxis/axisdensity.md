# 一根弱轴上的三次绝对值给全部光滑偶测试和无向边缘熵

**研究推导，待复核。** 用[弱轴势](weakpressure.md)、[单点棋盘](../anisotropy/range.md#增压与一个行列式)和[逐色热浴的熵式](single.md#先平滑每一个单点)。三维最近邻，$N\ge5$，$m_*(\beta)=0$，原平移不变态记 $\mu$。取 $a=\alpha/(1+\alpha)$，$p=1/(1-2a)$，$\alpha$ 仍表示原齐次磁场的压强余幂，$0<\alpha\le1/5$。

## 结论

令 $m=N+4$，对每点任取一个实偶函数 $f_i\in H^m(S^{N-1})$，单球面均值为零，只有有限个非零项。则
$$
     \boxed{\qquad
        \log\mu\exp\Big(\sum_i f_i(s_i)\Big)
                        \le C\sum_i\|f_i\|_{H^m}^{\,p}.
             \qquad}                                                \tag{1}
$$
特别令 $\bar\nu_i$ 为任意改权 $\nu$ 的单点无向轴边缘，$\bar\sigma$ 为均匀轴。对任意 $q>1/(2a)$，
$$
 \boxed{\qquad
    \sum_i\min\left\{D(\bar\nu_i\Vert\bar\sigma)^{q/2},\
                              D(\bar\nu_i\Vert\bar\sigma)\right\}
                                          \le C_q D(\nu\Vert\mu).
       \qquad}                                                      \tag{2}
$$
可取任意 $q>71/7$。从无向轴再作独立的各点报告也可。因 $q>2$，小改动按高次幂计，大改动按原熵计。实际只读一处无向轴时可以用普通数据处理，本式的费用可在全格直接相加。

## 只损失多项式的卷积逆

在弱轴势中取 $\phi(x)=x-c x^{3/2}$，$0<c<1/3$。则 $w\mapsto\phi(w^2)$ 凸，$-\phi$ 的 $(1-x)$ 展开除常数外系数非负，因为 $(1-(1-x))^{3/2}$ 从二次项起均为正，且 $1-3c/2>0$。设
$$
    L(e\cdot s)=\sigma\phi((e\cdot s)^2)-\phi((e\cdot s)^2),
                      \qquad e\in S^{N-1}.
$$
以 $P_l$ 为归一到 $P_l(1)=1$ 的轴对称 $l$ 次谐波。$L$ 作球面卷积在偶阶 $2l>0$ 的本征值为
$$
        \lambda_l=\int L(e\cdot s)P_{2l}(e\cdot s)d\sigma(s),
         \qquad
                |\lambda_l|\ge c_N(1+l)^{-(N+6)/2}.                 \tag{3}
$$
在 $l=1$ 时用 $\phi$ 严格递增，故与平方坐标的协方差严格正，$c_N$ 可读所选的 $c$。对 $l\ge2$，令 $x=(e\cdot s)^2$，$b=(N-1)/2$，$w(x)=x^{-1/2}(1-x)^{b-1}$，则
$$
    P_{2l}(\sqrt x)=\frac{(-1)^l}{(b)_l\,w(x)}
                           \partial_x^l [x^l(1-x)^l w(x)].
$$
右边为次数 $l$ 的多项式，对低次多项式正交，在一取一，故等式成立。$(b)_l$ 为上升阶乘。只剩 $c x^{3/2}$，分部 $l$ 次给
$$
          \lambda_l=
       \frac{c\,(3/2)^{\underline l}\,\mathrm B(2,b+l)}
                                      {(b)_l\,\mathrm B(1/2,b)}
       =C_N\frac{(3/2)^{\underline l}}{\Gamma(l+b+2)} .
$$
这里下划线表下降阶乘，其绝对值在 $l\ge2$ 为常数倍 $\Gamma(l-3/2)$。分部的边界值均消失，零端中间各次的乘积仍为 $O(x^2)$。Gamma 比值给 (3)。

因此任一所述 $f_i$ 可写为
$$
                 f_i(s)=\int L(v\cdot s) g_i(v)d\sigma(v),
             \quad \sigma g_i=0,\quad \|g_i\|_\infty\le C\|f_i\|_{H^m}.
$$
确实各偶阶依次除以 (3)，由 Sobolev 嵌入或再生核的维数公式即得。给 $g_i$ 加上 $\|g_i\|_\infty$ 不改积分，得到非负权。逐点独立选取方向，以 Jensen 转成各点一份 $L$，势强 $\|g_i\|_\infty$。棋盘按点铺满，每项使用[弱轴势 (1)](weakpressure.md#结论)，大系数直接用有界性，即得 (1)。

## 从光滑测试到真实密度

记 $d_i$ 为 $\bar\nu_i-\bar\sigma$ 对球面 $H^m$ 单位球的对偶范数，无向函数按球面偶函数理解。选取有限表上的近最优读数并在 (1) 作熵对偶，得
$$
                             \sum_i d_i^{1/(2a)}\le C D(\nu\Vert\mu).
                                                                    \tag{4}
$$
确实一项测试乘 $t_i\ge0$ 时只付 $C t_i^p$，优化后取有限集穷竭即可。

先按 $\nu$ 抽整张表，再只把 $i$ 点用原来给定邻点的单点条件核重抽，所得无向轴密度相对 $\bar\sigma$ 记 $b_i$。任意固定阶 $k$ 有 $b_i$ 的 $H^k$ 一致上界，且 $c_0\le b_i\le C_0$，因为入射场有界。令 $D_i=D(\bar\nu_i\Vert b_i\bar\sigma)$。逐色给出其余点后，原图条件核在该色是乘积，用条件熵链式、边缘相对熵之和不超过对乘积的联合熵及数据处理，
$$
                                \sum_i D_i\le2 D(\nu\Vert\mu).
$$
由 Pinsker 和 Sobolev 嵌入，
$\|b_i-1\|_{H^{-m}}\le d_i+C\sqrt{D_i}$。与 $H^k$ 上界插值得
$$
        \|b_i-1\|_2\le C_k(d_i+\sqrt{D_i})^{k/(k+m)} .
$$
最后
$$
          D(\bar\nu_i\Vert\bar\sigma)\le
                   2D_i+\log\int b_i^2\,d\bar\sigma
                 \le 2D_i+\|b_i-1\|_2^2 .
$$
选 $k$ 大到 $q k/(k+m)>1/(2a)$。若 $D_i\le1$，右边取 $q/2$ 次幂不超过 $C(d_i^{1/(2a)}+D_i)$，用到 $d_i$ 本身有界。$D_i>1$ 时按原熵即至多 $C D_i$。结合 (4) 得 (2)。
