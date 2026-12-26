# 逐步增加读数所耗的信息

**研究推导，待复核。** 在[三维自由 XY 的删角几何](capacity.md)取有限的 $g$，不用带权压强。以下给[单调阶梯的链](../equality/chain.md)一个可相加的界。每一步准许先观察前面已编码的消息，再选本步的编码方式。

## 正规态上的差异

用 $\mathcal K_{\rm loc}$ 上的 $M,b,\Omega$。设
$$
       Q^c=D_0\subset D_1\subset\cdots\subset D_n\subset D,\qquad
       N_j=M\cap\mathcal N(D_j).
$$
记 $\mathcal S$ 为所有在 $M'$ 上等于真空的正规态，态定义在 $\mathcal B(\mathcal K_{\rm loc})$ 上。$\mathcal T(P)$ 为形如
$$
             T(Z)=\sum_k v_k^* Z v_k,\qquad
             v_k\in P,\qquad\sum_k v_k^*v_k=1
$$
的通道，允许可数多项，求和取强极限。

令 $Y$ 遍历真实 $D_j$ 上的正收缩列，取
$$
  d_j=\inf_{\rho\in\mathcal S}\
       \sup_{\substack{T_0,T_1\in\mathcal T(N_{j-1})\\Y}}
               |\rho(T_0(b(Y))-T_1(b(Y)))|.
$$
则
$$
                  \boxed{\qquad \sum_{j=1}^n d_j^2\le 2g .\qquad}     \tag{1}
$$

取相互独立的均匀二元变量 $J_1,\ldots,J_n$。以真空为根，对已有前缀 $h=(J_1,\ldots,J_{j-1})$ 的每一态 $\rho_h$，按上式选取 $T_0,T_1,Y$，使差异至少为 $(d_j-\epsilon)_+$，并令 $\rho_{ha}=\rho_h\circ T_a$。因为每项只用 $M$ 的算子，所有态仍在 $\mathcal S$ 中。又因 $N_k$ 对 $k\ge j$ 都与 $b(Y)$ 对易，本次 $Y$ 的期望在每个儿子下面的全部叶子中不再改变。

每个叶子的正规态取可数向量分解，纯化标号列入 $B$。用[矩阵块读出的同一提升](capacity.md#矩阵块的相干读出)取格点向量代表，叶子在 $W,Q^c$ 各自的边缘都与真空的相应边缘迹距趋零。故以 $J=(J_1,\ldots,J_n)$ 作经典标号，[经典编码的上界](../action/capacity.md#一个恒等式)给
$$
          \lim_{\mathscr U}I(J:D)\le g.
$$
对 $I(J_j:D\mid J_1,\ldots,J_{j-1})$，给定前缀分别测量其 $Y,1-Y$。两个后验二元分布的成功率相差至少 $(d_j-\epsilon)_+$，这里已取超滤极限。两态对均值的相对熵各由二元 Pinsker 界给出至少 $(d_j-\epsilon)_+^2/2$。按前缀平均，再按 $j$ 用链式公式，相加后令 $\epsilon\downarrow0$，即得 (1)。

事实上 (1) 仍成立，若把 $d_j$ 提高为
$$
  \widetilde d_j=\inf_{\rho\in\mathcal S}\
       \sup_{\substack{\rho_0,\rho_1\ \text{正规态}\\
        \rho_0|_{N_{j-1}'}=\rho_1|_{N_{j-1}'}=\rho|_{N_{j-1}'}\\ Y}}
                  |\rho_0(b(Y))-\rho_1(b(Y))| .                       \tag{2}
$$
理由是 $\rho_0,\rho_1$ 在 $M'$ 上也都等于真空，且保持前面的每个读数。直接把它们选作儿子即可，只在最后一步把叶子提升到格点。甚至可把 (2) 中对 $N_{j-1}'$ 的限制换成对 $M'$ 以及 $D_{j-1}$ 上各个单次压缩的限制。

## 投影与对易

设 $p_0,p_1\in N_{j-1}$ 为非零投影，各自有一小段时间平移仍在 $N_{j-1}$。若某个 $Y$ 和实数 $a>b$ 满足
$$
             p_0 b(Y)p_0\ge a p_0,\qquad
             p_1 b(Y)p_1\le b p_1 ,
$$
则 $d_j\ge a-b$。用[中心支撑](capacity.md#中心支撑)于 $N_{j-1}$，可选两通道使输出支撑分别在 $p_0,p_1$ 内，且不依赖于输入。这里亦可取无界的阶梯 $Q$，只要 $Q^c$ 含一块无界开象限，使真空由该处的算子循环生成，见[远处制备](reset.md#真空生成的部分)。

还可在 (1) 用下列**任意对易子**的下界，完全去掉投影要求：
$$
       d_j\ \ge\ \inf_{\rho\in\mathcal S}
            \sup_{X,u,v,Y}
                |\rho(u^*[b(Y),X]v)|,                                \tag{3}
$$
其中 $X,u,v$ 为 $N_{j-1}$ 中任意收缩。固定 $\rho$，记 $Z=b(Y)$。取两个列
$$
      c=2^{-1/2}(u,X^*u)^{\rm T},\qquad
      d=2^{-1/2}(Xv,-v)^{\rm T}.
$$
它们范数至多一，$c^*d=0$。各在不同的新行补上缺少的正平方根，仍记 $c,d$，便有 $c^*c=d^*d=1$ 且 $c^*d=0$。取两列 $(c\pm e^{i\theta}d)/\sqrt2$ 作两通道的 Kraus 列，期望之差为
$$
         2\Re e^{i\theta}\rho(c^* Z d)
           =\Re\left(e^{i\theta}\rho(u^*[Z,X]v)\right).
$$
其中 $Z$ 在列标号上恒等。优化相位得 (3)。同一证法允许 $u,v$ 取任意长的收缩列、$X$ 取列标号上的收缩矩阵。

在第一步 $\widetilde d_1$ 的内侧限制恰为同一 $\mathcal S$，与 $\rho$ 无关。因此 (3) 的右边可改用真空且左边用 $\widetilde d_1$。若 $M\Omega$ 稠密，便有
$$
               \widetilde d_1=0
                    \quad\Longleftrightarrow\quad N_1=M.
$$
只有第一步时不需对其它状态取下确界。多步时 (3) 的下确界必须保留，因先前的信息可能已经改变下一步所见的态。

故若存在 $\gamma>0$ 使任一严格链的每个严格步，其 (2) 或 (3) 的右边至少为 $\gamma$，则值不同的代数至多有 $1+2g/\gamma^2$ 个。[阶梯平移](../equality/chain.md#单步引理)即可适用。这里未由单次不对易推出与步长及输入态无关的正下界。
