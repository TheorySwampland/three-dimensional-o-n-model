# 将实场的全部列加到双端探针

**研究推导，待复核。** 在[平方模比较](quadratic.md)中还可同时移动两枚探针的均值。用一份球面作用得到的全部场列，再添任意两枚端点的单点列，便可检验[有号一访余量](gram.md)。本页只在高斯槽上作此结论，需两枚自由探针的方差乘积给标记核的平方提供上界。

## 余量所在的空间

仍用[两自由探针](quadratic.md#结论)的 $I,i,k,Y,C,F,\mathbb E_*,a,b,w,m$。$h_r=\mathbb E Y_r$ 是高斯平移，$h^v$ 是全体位置上 $h_r\cdot v$ 组成的列。写
$$
 \sigma_i^2=\mathbb E_*|Y_i-\mathbb E_*Y_i|^2,\qquad
 \sigma_k^2=\mathbb E_*|Y_k-\mathbb E_*Y_k|^2 .
$$
把 $i,k$ 也添回为槽，记其开路核为 $H$，两条指定路为 $R$。设 $w>0$。则有
$$
 \boxed{\quad
     m\le\sigma_i\sigma_k
        \ \Longrightarrow\
    H(i,u) H(k,u)-R(i,u;k,u)\ge0
   \quad\left(u\in\operatorname{span}\{h^v,\ e_i,\ e_k:
                                 v\in\mathbb R^N\}\right).
       \quad}                                                       \tag{1}
$$
这不是[满秩场检验 (4)](gram.md#场张满后的检验)的全部条件。该处二次型的另一根单点列可以在 $i,k$ 以外。

## 移动平方模探针

固定单位向量 $v$。以下期望和协方差都在 $*$ 律中，写
$$
 \begin{gathered}
  Y_i^v=v\cdot Y_i,\qquad t_i=\mathbb E_*Y_i^v,\qquad
  Y_k^v=v\cdot Y_k,\qquad t_k=\mathbb E_*Y_k^v,\\
  c=w-ab-m^2,\qquad
  r=\operatorname{Cov}_*(Y_i^v,|Y_k|^2)-m t_k,\qquad
  s=\operatorname{Cov}_*(Y_k^v,|Y_i|^2)-m t_i,\qquad
  d=m/2-\operatorname{Cov}_*(Y_i^v,Y_k^v).
 \end{gathered}
$$
先证
$$
             \boxed{\quad
             \begin{pmatrix}
                  2bm&-c&r\\
                  -c&2am&s\\
                  r&s&2d
              \end{pmatrix}\succeq0 .
             \quad}                                                 \tag{2}
$$
把 $Y_i,Y_k$ 分别换成 $Y_i+\alpha v,\ Y_k+\beta v$ 得到 $a',b',w'$，$m$ 不变。因为 $\sqrt{a'b'}\ge\sigma_i\sigma_k\ge m$，[双边估计 (1)](quadratic.md#结论)给 $|w'-a'b'-m^2|\le2m\sqrt{a'b'}$。对非零实数 $x,y$，
$$
                 2xy(w'-a'b'-m^2)\le2m(x^2 b'+y^2 a').
$$
取 $\alpha=-z/(2y),\ \beta=-z/(2x)$，展开后右边减左边恰为 (2) 在 $(x,y,z)$ 上的二次型，故由连续性得证。

## 放回两枚槽

任意所需列均写成 $u=\xi e_i+\eta e_k+\lambda h^v$。令 $X=\xi+\lambda t_i,\ Y=\eta+\lambda t_k$。则
$$
 \begin{aligned}
     wH(i,u)&=bX+mY+\lambda r,\\
     wH(k,u)&=aY+mX+\lambda s,\\
     wR(i,u;k,u)&=XY-\lambda^2 d .
 \end{aligned}                                                       \tag{3}
$$
核对含场的部分。平方模矩的生成函数除常数后为
$$
      \det(I-CZ)^{-N/2}\,
        \exp\left(\sum_p(h^{e_p})^\top Z(I-CZ)^{-1}h^{e_p}\right),
$$
其中 $Z$ 是槽变量对角阵，$e_p$ 在这个求和中表示内部空间的正交基。取全体槽各一次，得到 $Fw$。对探针 $i$ 沿 $v$ 的平移微分，右边取系数给 $2Fw H(i,h^v)$，左边的真实矩给 $2F\mathbb E_*[Y_i^v |Y_k|^2]$。再对 $k$ 作同一微分，得
$$
        4\mathbb E_*Y_i^vY_k^v
                        =2m+4wR(i,h^v;k,h^v).
$$
而 $wR(i,i;k,h^v)=t_k$，因为第一条路只可占用 $i$，另一条路在删去 $i$ 的图里作场微分。$R(i,k;k,h^v)=0$ 因两路不交。由对称性及[双端系数](quadratic.md#对两枚端点的有号检验)得到 (3)。

由 (3)，所求二次型乘 $w^2$ 后，关于 $(X,Y,\lambda)$ 的对称阵为
$$
 Q=\begin{pmatrix}
 bm & -c/2 & (bs+mr)/2\\
 -c/2 & am & (ar+ms)/2\\
 (bs+mr)/2 & (ar+ms)/2 & rs+wd
 \end{pmatrix}.
$$
若 (2) 的矩阵为 $L$，直接展开给 $\det Q=w\det L/8$。在 $L$ 严格正定时，$Q$ 的前两个顺序主子式严格为正，再用行列式即得 $Q\succ0$。一般情形把 $a,b,m,d$ 都加同一小正数，保持 $c,r,s$，令 $w=ab+m^2+c$ 同时更新。$L$ 的三个对角元均严格增加，且更新后 $w>0$。取极限即得 $Q\succeq0$，证明 (1)。

即使 $m>\sigma_i\sigma_k$，(2) 的下方二阶主子阵及位置 $1,3$ 的主子阵仍半正定。确实在上面的位移选取中，令 $x\to0$ 或 $y\to0$，对应的 $\beta$ 或 $\alpha$ 先趋于无穷，故若另一探针方差非零，离开任意大紧集后仍可平方双边估计的下界。退化的探针可加小独立高斯先作逼近。特别有
$$
          |r|^2\le4 b m d,\qquad |s|^2\le4 a m d .
$$
这是只用一枚平方模与一枚线性量时保留方向缺额的估计。

## 任意实场的球面比较

回到任意有限实场的单位球面自旋，允许全体分量同时被施加实场。用 $J_{ij}\ge0$ 各向同性点积耦合，不加二次项。以 $\mathbf X_i=\sqrt2s_i$ 和
$$
     M_i=\mathbb E s_i,\qquad
     C_{ik}=\operatorname{Cov}(\mathbf X_i,\mathbf X_k)
$$
记均值与协方差，注意均值不乘 $\sqrt2$。$K_{ik}$ 是[实场比较](../../continuity/real-wick.md#被标记的一条路)中按 $\mathbf X$ 单位的标记核。任意两点包括相同点都有
$$
     \boxed{\qquad
             C_{ik}^\top C_{ik}\preceq K_{ik}^2(I_N-M_k M_k^\top).
            \qquad}                                                \tag{4}
$$
交换两点可控制另一侧。因此即使没有共同空轴，也可以保留沿任一实际输出轴的端点磁化折扣。若 $K_{ik}>0$，对实单位向量 $v$，还得到
$$
           K_{ik}-v^\top C_{ik}v\ \ge\
                  \tfrac12 K_{ik}\max\{(v\cdot M_i)^2,(v\cdot M_k)^2\}.
$$

为证，先通过[实高斯槽逼近](../../continuity/real-wick.md#由实高斯回到球面)传递[平方模比较 (1)](quadratic.md#结论)。即用充分大整数 $l$，无场高斯的每色协方差为 $(lI-J/2)^{-1}/2$，实场通过完成平方放入均值。每点放 $l$ 个旧槽，另外的两枚探针复制 $i,k$ 的行，各自再加任意实向量 $a_0,b_0$，不改已有槽。所需非负矩阵分解由 $\big(lI-J/2\big)^{-1/2}$ 的开方级数给出。这里探针并不在 $*$ 律中加权。该律正是各点带一个形状为 $l+N/2$、率为 $l$ 的平方半径的图，再按含实场的方向配分归一。上述证明所用的实场和标记路的绝对收敛上界允许乘任意固定次半径多项式。故实矩传至球面，$m$ 传至 $K_{ik}$。具体地，$m$ 中直达边给 $(lI-J/2)^{-1}_{ik}$，内部的简单路给该文 (3) 的第二项乘二。两枚新探针的平移不影响 $m$。

令
$$
       a'=1+2a_0\cdot M_i+|a_0|^2,\qquad
       b'=1+2b_0\cdot M_k+|b_0|^2 .
$$
由于真实自旋模长恒定，平方模比较传至
$$
       \left|\sqrt{a'b'+2a_0^\top C_{ik}b_0}-\sqrt{a'b'}\right|
                            \le K_{ik}.                             \tag{5}
$$
取 $a_0=t v$，$v$ 为单位向量，令 $t\to+\infty$，则 $|v^\top C_{ik}b_0|\le K_{ik}\sqrt{b'}$。对任意实列 $z$ 及任意非零实数 $u$，用 $b_0=z/u$，再乘 $|u|$，给出
$$
        |C_{ik}z|^2\le K_{ik}^2\left(|z|^2+2u M_k\cdot z+u^2\right).
$$
按 $u$ 优化即得 (4)。最后一个方向差的下界用 $1-\sqrt{1-r}\ge r/2$。本节没有用 (1) 中的额外方差条件。
