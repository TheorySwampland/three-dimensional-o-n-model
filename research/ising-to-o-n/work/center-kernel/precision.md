# 先给外邻再增加任意精度的中层观测

## 一　精度矩阵

沿用[真实外邻](neighbor.md)的 $U,X,Y,q,F,g_-,A,C$ 及球面乘积先验。取任意实矩阵 $R$，列数为中层的欧氏维数，给出
$$
                      H=RX+G
$$
和整个 $U$，其中 $G$ 为独立标准高斯。还可让 $R$ 依赖 $U$，先假设其范数有界。记
$$
            D(X)=\nabla F(X),\qquad Q_i=\mathbb E[D_i(X)\mid U,H].
$$
则
$$
 \boxed{\quad
       \mathbb E\frac{\sum_i|Q_i|^2}{1+\|R\|^2}
                            \le C_{\beta,N} g_- .
 \quad}                                                             \tag{1}
$$
若 $R^*R$ 是逐点分块对角矩阵，第 $i$ 块的范数记为 $r_i$，则更有
$$
 \boxed{\quad
        \sum_i\mathbb E\frac{|Q_i|^2}{1+r_i}
                          \le C_{\beta,N}g_- .
 \quad}                                                             \tag{2}
$$
两式都允许在定义 $Q_i$ 时另给出根据 $U$ 和已读记录逐点选取的 $X$ 前缀。此处次序不看 $H$，在读 $i$ 之前用前缀、$U,H$ 作预测。对外邻换成 $Y$ 也成立。特别地，给出 $U$ 和 $X+\tau G$ 后的梯度预测平方和至多 $C_{\beta,N}(1+\tau^{-2})\Delta_j$。这一噪声依赖比[一般反对称多项式](reveal.md)的擦除证明温和，但适用读数不同。

## 二　保留一份精度更高的观测

令 $G',G''$ 为两份独立标准高斯，独立于真实三层。置
$$
               H'=\sqrt2 RX+G',\qquad H=(H'+G'')/\sqrt2 .
$$
先给出 $U,H'$，按[逐点流](neighbor.md#二保留两项相对熵)对 $X$ 作三角变换。用向量场
$$
                  v_i(s)=\Pi_s b_i,\qquad
             b_i=b_i(U,H',X_{<i}) ,
$$
其中 $X_{<i}$ 表示原记录前缀。令 $X_t$ 是输出，$J_t$ 是 Jacobian。先对有界的 $b_i$ 使用。
若是 (1)，统一记 $r_i=\|R\|^2$。若是 (2)，取各自的块范数。则
$$
 \begin{aligned}
    t\mathbb E\sum_i D_i(X)\cdot b_i
       &+\tfrac12\mathbb E[B_A(X_t,X)+B_C(X_t,X)]
        +\tfrac12 D(\operatorname{Law}(X_t)\Vert q)\\
       &\le g_-+C_{\beta,N}t^2 \mathbb E\sum_i
                         (1+r_i+|(R^*G')_i|)|b_i|^2 .               \tag{3}
 \end{aligned}
$$

事实上，估计 $(U,X_t)$ 的联合熵改变量，先保留 $H'$ 并以原条件高斯密度 $h(U,X,H')$ 为参考，再用数据处理去掉 $H'$，得到上界
$$
 -\mathbb E\log J_t
    +\mathbb E\log\frac{h(U,X,H')}{h(U,X_t,H')}
   =-\mathbb E\log J_t
      -\sqrt2\,\mathbb E[G'\cdot R(X_t-X)]
       +\mathbb E|R(X_t-X)|^2 .
$$
在[外邻变分](neighbor.md#二保留两项相对熵)中按 $X_i$ 分部积分的条件律还乘了 $h(U,X,H')$。于是 Jacobian 一阶项中多出
$-\sqrt2\,t\mathbb E\sum_i v_i(X_i)\cdot(R^*G')_i$，
与上式改变符号后的一阶项抵消。单点位移至多 $|t|\,|b_i|$，减去一阶项后的余量至多 $C t^2 |b_i|^2$。与该文相同的其它二阶估计即给 (3)。

## 三　消去随机权

不能直接在 (3) 中将 $|(R^*G')_i|$ 取平均，因为 $b_i$ 可以读 $H'$。令 $a_i=a_i(U,H,X_{<i})$ 为有界向量，取
$$
        b_i=\mathbb E_{G''}a_i(U,(H'+G'')/\sqrt2,X_{<i}).
$$
于是 (3) 的一阶项不变，即可将其中 $b_i$ 换成 $a_i$。而且
$$
   \mathbb E[(1+r_i+|(R^*G')_i|)|b_i|^2\mid U,X]
              \le C_N(1+r_i)\mathbb E[|a_i|^2\mid U,X].              \tag{4}
$$
确实固定 $U,X$ 后，$b_i$ 是函数 $a_i$ 的标准高斯平均，输入为 $(G'+G'')/\sqrt2$ 再加固定平移。对 $G'$ 的任一单位向量方向 $e$ 有
$$
       \partial_e b_i=\mathbb E_{G''}[(e\cdot G'')a_i],
                 \qquad \mathbb E_{G'}|\partial_e b_i|^2
                                   \le \mathbb E_{G',G''}|a_i|^2 .
$$
用高斯分部积分，
$$
     \mathbb E_{G'}[(e\cdot G')^2|b_i|^2]
         =\mathbb E_{G'}|b_i|^2
             +2\mathbb E_{G'}[(e\cdot G') b_i\cdot\partial_e b_i]
         \le C\mathbb E_{G',G''}|a_i|^2 .
$$
最后一步用 Cauchy 吸收平方项。$(R^*G')_i$ 中每个标量坐标的方向范数至多 $\sqrt{r_i}$，故得 (4)。

现将 $a_i$ 取为 $Q_i/(1+r_i)$，其中 $Q_i$ 也允许使用前缀。代入 (3) 丢掉非负项，再用 (4)，一阶项的系数即为 (1) 或 (2) 的左端，二阶项的系数至多为它的常数倍。选择固定充分小的正 $t$ 即得结论。

本估计允许给部分格点较高观测精度，而只在相应的梯度分量上按精度折算。将所有精度同时送到无穷时，仍未得到不带折算因子的整层梯度平方和界。
