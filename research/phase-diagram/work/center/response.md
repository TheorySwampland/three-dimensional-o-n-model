# 相邻两点删去一枚场腿时预测律有多近

**研究推导，待复核。** 使用[净次数与场重数](../interface/field.md)的记号，固定可见平面以外的记录及净次数 $b$。这里只需要关于正场重数的一个实稳定齐次多项式 $P(u)$，$u>0$，系数非负，次数 $B\ge1$。按各单项式在 $u$ 的值归一，得到非负整数列 $k$ 的概率，$\sum_i k_i=B$。令
$$
      a_i=\mathbb E k_i,\qquad
      L=\operatorname{diag}(a),\qquad
      C=L-\operatorname{Cov}(k),\qquad H=L^{-1}C
$$
并略去均值为零的点。[场重数式 (1)](../interface/field.md#记号与结论)给 $C$ 逐项非负且半正定，$H$ 是随机矩阵。两点 $i,j$ 的缺口记为
$$
        d_{ij}=1-\frac{C_{ij}}{a_i a_j}
                 =\frac{\mathbb E[k_i(k_j-\mathbf1_{i=j})]}{a_i a_j}
                       \in[0,1].
$$

## 局部比较

对任意点集 $U$ 及任意 $i,j$ 有
$$
 \boxed{\qquad
    |H_i(U)-H_j(U)|
                 \le 4\sqrt{d_{ij}\,[H_i(U)+H_j(U)]}.
 \qquad}                                                            \tag{1}
$$
这里 $H_i$ 表示第 $i$ 行概率。特别两行的总变差至多 $4\sqrt{d_{ij}}$，可以在达到最大事件差的集合和补集之间取质量之和不超过一者。若 $d_{ij}=0$，则两行相等。重要的是右端只在所比较的两行上读取概率，不给 $U$ 中每个点都加一份无关的场腿代价。

## 证明

在 $u$ 处写两个对称型
$$
         G=-D^2\log P,\qquad T=\tfrac12 D^3\log P .
$$
对每个非负列 $z$，有 $T(z,v,v)\ge0$，$v$ 可为实列。给出所需的谱表示。在固定实方向 $v$ 上，
$$
            P(w+t v)/P(w)=\prod_\ell (1+t\lambda_\ell(w)).
$$
全部 $\lambda_\ell(w)$ 实，只取正的基点 $w$。若 $z\ge0$，还可写
$$
     \frac{D_z P(u+t v)}{P(u+t v)}
         =\sum_{\ell=1}^B\frac{z_\ell^*}{1+t\lambda_\ell(u)},
       \qquad z_\ell^*\ge0,\qquad
       z_\ell^*=1\ \text{当 }z=u .                                  \tag{2}
$$
确实，$P(v+xu+yz)$ 是在 $x,y$ 上实稳定的多项式，关于 $x$ 的次数始终是 $B$。在 $y=0$ 时的对数 $y$ 导数是实有理函数，在 $x$ 的上半平面有非正虚部。可先将 $y$ 取为正虚数，按 $y$ 的根分解再下降至零。这个有理函数在无穷远为零，因而只有简单实极点及非负留数。极点只可能在 $x=-\lambda_\ell(u)$。重根处将留数在对应指标间等分。回到 $t=1/x$ 并用齐次性，得到 (2)。该选择对 $z$ 线性，因此 $0\le z\le u$ 时各 $z_\ell^*\le1$。

比较 (2) 两次系数，有
$$
           G(z,v)=\sum_\ell z_\ell^*\lambda_\ell(u),
         \qquad T(z,v,v)=\sum_\ell z_\ell^*\lambda_\ell(u)^2 .
$$
特别 $0\le T(z,\cdot,\cdot)\le G$ 对 $0\le z\le u$ 在二次型序下成立。令 $v_i=(u_i/a_i)e_i$，$z=u\mathbf1_U$。对 $v=v_i$，所有 $\lambda_\ell$ 非负、和为一。于是
$$
  \begin{aligned}
    G(z,v_i)&=H_i(U),\qquad G(v_i,v_j)=1-d_{ij},\\
    0&\le H_i(U)-T(z,v_i,v_i)
           \le \min\{H_i(U),1-G(v_i,v_i)\}.
  \end{aligned}
$$
而 $G(v_i,v_i),G(v_j,v_j)\le1$，由 Cauchy 两者都至少为 $(1-d_{ij})^2$。因此每个误差至多 $\sqrt{2d_{ij}H_i(U)}$ 或其 $j$ 版本。两项 $T$ 的差由极化及 Cauchy 至多为
$$
 \begin{aligned}
 &\sqrt{G(v_i-v_j,v_i-v_j)\,T(z,v_i+v_j,v_i+v_j)}\\
 &\hspace{12mm}\le 2\sqrt{d_{ij}\,[H_i(U)+H_j(U)]}.
 \end{aligned}
$$
相加即得 (1)。

## 不需要对数的带权版本

上面的第三次微分对 $z$ 线性。对任意实向量 $f$、常数 $c$，还有
$$
 \boxed{\qquad
   |(H_i-H_j)f|^2
     \le 16 d_{ij}\sum_l(H_{il}+H_{jl})(f_l-c)^2 .
 \qquad}                                                            \tag{3}
$$
事实上将 $T$ 第一项固定为 $u_l e_l$，所得正型记为 $T_l$，记 $e_{il}=H_{il}-T_l(v_i,v_i)$。则 $0\le e_{il}\le H_{il}$，且 $\sum_l e_{il}\le2d_{ij}$。于是
$$
       \left|\sum_l e_{il}(f_l-c)\right|
                       \le\sqrt{2d_{ij}\sum_l H_{il}(f_l-c)^2}.
$$
对 $j$ 同理。剩下两项之差是 $\sum_l(f_l-c)T_l(v_i-v_j,v_i+v_j)$。由各 $T_l$ 的 Cauchy 再求和，模至多
$$
  \sqrt{\sum_l T_l(v_i-v_j,v_i-v_j)
                    \sum_l (f_l-c)^2 T_l(v_i+v_j,v_i+v_j)} ,
$$
仍由上节同一上界控制。相加平方得 (3)。亦即
$$
          \sum_{l:H_{il}+H_{jl}>0}
                 \frac{(H_{il}-H_{jl})^2}{H_{il}+H_{jl}}
                              \le16 d_{ij}.
$$
对给定记录的 $P=A_b$，去掉 $i$ 处的一枚标记场腿后，平均场重数由 $a$ 变成 $a-H_i$。因而 (3) 直接控制两份仅有一枚净次数移动的记录之间的平均重数差。
