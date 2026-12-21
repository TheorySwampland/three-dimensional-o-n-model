# 稀疏定荷态的横向量子涨落

取[密度趋零的共同方向](charge-dilute.md)的模型、记号和两条尺度条件 (1)。$N\ge4$，$2\le d\le\lfloor N/2\rfloor$。在 $d$ 个平面中，只取第一平面荷为 $q$、其余为零的单位首向量 $\psi$，并用 $\langle\cdot\rangle$ 表示在它上面的读数。$P=K/\lambda_q$ 在总荷 $q$ 上为正压缩。本页改用固定的光滑窗，先证局部荷的标量集中，再给涨落。以下为研究证明，待复核。

## 结论

取边长 $l$ 的方块，$V=l^2$，$m=xV$，$M=\mu m\to\infty$。以 $y_i$ 为块内格点按 $l$ 缩放到单位正方形的位置。给定任意有限组光滑紧支测试 $v_j:(0,1)^2\to\mathbb C^{d-1}$，置
$$
  H(v)=\frac12\begin{pmatrix}0&v^*\\v&0\end{pmatrix},\qquad
  B(v)=m^{-1/2}\sum_i J_{\{i\}}(H(v(y_i))),\qquad W(v)=e^{\mathrm i B(v)} .
$$
内积 $(v,w)=\int_{(0,1)^2} v(y)^* w(y)\,dy$。可在各 $W$ 之间留任意整数时间 $0\le n_j=o(m)$。则
$$
 \boxed{\quad
 \lim \left\langle W(v_1)P^{n_1} W(v_2)\cdots P^{n_{k-1}} W(v_k)\right\rangle
      =\exp\!\left\{-\tfrac18\Big\|\sum_j v_j\Big\|^2
                   -\tfrac{\mathrm i}4\sum_{j<h}
                                      \operatorname{Im}(v_j,v_h)\right\}.
 \quad}                                                              \tag{1}
$$
右边是 $d-1$ 个复自由度的 Weyl 真空泛函。若只读一根共同实方向，则是二维白噪声的特征泛函，方差系数 $1/4$。对不同复方向，次序依赖由第二项给出。此处没有重标时间到 $m$ 的量级，也不声称已识别该量级的色散。这个定荷态的高斯涨落与临界零场磁窗的非高斯性问题不相冲突。

## 一　从方块到任意光滑窗

对实表 $h$ 写 $T_h=\sum_a Q_a(h)$，$Z_h=Q_1(h)-Q_2(h)$。若 $|h|\le1$，支撑离块边至少一层，且 $\mathcal E(h)\le D$，则
$$
                    \langle |T_h|\rangle \le C m+ C_D/\mu .         \tag{2}
$$
第一常数与 $D$ 无关。沿用[块偏移 (4)](charge-dilute.md#一连续过渡的窗)的证明，取 $b=1/4$，$u=\mu/2$，在每块独立选 $\pm h$。允许表本身有负号，$\arccos$ 的自变量模一致小于一，过渡代价每块至多 $C_\beta D$。对没有镜面对称的 $h$，各块按块编号奇偶预先作两个方向相应的反射，使跨切口复制后表的位置相符。原态在这些镜像下同律。故以块号 $a$ 记所放的表 $h_a$，有
$$
        \log\left\langle\exp(u\sum_a\pm Z_{h_a})\right\rangle
              \le E_q+(A/V)(C_\beta D+V g_L(\mu)).
$$
取所有符号并用 Jensen 得 $\langle |Z_h|\rangle\le C m+C_D/\mu$，因为 $E_q+A g_L(\mu)=\mu q$。各余轴平面荷在 $\psi$ 上的平方范数至多 $C_\beta D/\mu$，由[只在余轴间的旋转](charge-order.md#三把方向读数移到全层)和 $d_{q+1}\ge\mu$。这证明 (2)。

令 $h_i=h(y_i)$ 取任意固定实光滑紧支测试。现在有
$$
           \left\langle\left|\frac{T_h}m-\int h\right|\right\rangle
                                         \longrightarrow0.          \tag{3}
$$
事实上取固定小的二进比例 $\epsilon$，以边长 $\epsilon l$ 的[边条方窗](charge-dilute.md#结论)归一到系数和为一，记此格点卷积核为 $p$，原点放在中心附近。小方窗也满足两条尺度条件。故按 $h_i$ 为权将小方窗平移后求和，由该文的标量集中及平移不变，得到 (3) 对 $p*h$ 成立，右端积分仍取 $h$。具体地 $\langle|T_{p(\cdot-i)}-x|\rangle=o(x)$，每个中心的误差一致。另一方面 $\|h-p*h\|_\infty\le C_h\epsilon$，支撑仍在块内，且格边能量有固定上界。对差除以 $C_h\epsilon$ 后应用 (2)，先取极限再送 $\epsilon\to0$ 即可。这个次序只需 (2) 第一项的常数与 $D$ 无关。

## 二　升荷与交换子

下面所有测试都固定，也允许同一紧支撑内一致有界且一阶导一致有界的误差测试。由[双重交换子 (3)](charge-wave.md#二两个精确的和式)有
$$
   \|B(v)\psi\|\le C_v,\qquad
   \|(B(v)+\mathrm iB(\mathrm i v))\psi\|\le C_v/\sqrt M .            \tag{4}
$$
确实 $H(v)+\mathrm iH(\mathrm i v)$ 只有第一行与其余列交叉的项，升第一平面一荷。各个余平面分别取另一荷为负一，在[联合荷能量](charge-sum.md#定理)上谱差至少为 $d_{q+1}+d_{q+2}\ge 2\mu$。把每个复系数分成实部和虚部，用余轴升荷估计再除以 $\sqrt m$ 即得。降荷向量在除以 $\sqrt m$ 前的平方范数至多为 $C_v(m+\mu^{-1})$。同理对逐点 Hermite 矩阵表 $H_i$，范数和各元格边能量一致有界时，
$$
     \left\|\left(\sum_i J_{\{i\}}(H_i)-T_{(H_i)_{11}}\right)\psi\right\|
                                                 \le C\sqrt m .      \tag{5}
$$
第一行以外的方块使用余轴旋转即可。以上各表均在本块以外为零。

记 $\omega(v,w)=\tfrac12\operatorname{Im}(v,w)$。若 $U$ 是有限个 $W(t v_j)$ 的乘积，$0\le t\le1$，则
$$
   \left\langle [B(v),U]\right\rangle
                =-t\sum_j\omega(v,v_j)\langle U\rangle+o(1).          \tag{6}
$$
误差一致。还可把左边的交换子只作用在一个指定因子上，保留其余因子的次序，右边只留对应项。

验证局部计算。各点在有限球谐截断内作矩阵共轭，$[J(H),J(G)]=J([H,G])$ 按复线性延伸。于是
$$
   W(tw)^* B(v) W(tw)-B(v)
       =\frac{t}{m}\sum_i J_{\{i\}}\big(\mathrm i[H(v_i),H(w_i)]\big)
                      +m^{-3/2}\sum_i J_{\{i\}}(R_i),
$$
写 $v_i=v(y_i)$，$w_i$ 类似。$R_i$ 是范数与格边能量一致有界的 Hermite 表，由有限矩阵的 Taylor 公式及一阶空间导数的相同估计即可。若还需移过右面的其它因子，第一项只增加同样阶的余项。对余项用 (5) 与 (2)，其放在最右、前面乘上述任一幺正词后的期望为 $o(1)$。确实所有 $T_h$ 与这些词对易，所以 $|\langle U T_h\rangle|\le\langle |T_h|\rangle$。主项的第一对角元为 $-\tfrac12\operatorname{Im}(v_i^* w_i)$，(5) 及 (3) 即给所称公式。所有移项也可直接在光滑向量上进行，有限截面上的转动保持每点球谐次数。

## 三　有序乘积

写 $U(t)=\prod_j W(tv_j)$，$F(t)=\langle U(t)\rangle$，$v=\sum_j v_j$，$X=B(v)$，$Y=B(\mathrm i v)$。逐个因子求导，将相应生成元向右移到底，(6) 给
$$
        F'(t)=\mathrm i\langle U(t)X\rangle
              -\mathrm i t\sum_{j<h}\omega(v_j,v_h)F(t)+o(1).
$$
另一方面 (6) 给 $\langle[X,U(t)]\rangle=o(1)$，以及
$\langle[Y,U(t)]\rangle=t\|v\|^2F(t)/2+o(1)$。用 (4) 于右向量及其伴随于左向量，
$$
       2\langle U(t)X\rangle
              =\mathrm i\langle[Y,U(t)]\rangle+o(1).
$$
代回并从 $F(0)=1$ 积分至一，得到 (1) 无时间幂的情形。这里对角元确定的相位来自有序乘积中的一次交换子，单独的实方差不能确定符号。

## 四　加入时间

对任意一段乘积 $U=\prod_{j=h}^k W(v_j)$，记其各点对应的酉转动为 $R_i$，也视为实正交矩阵。有
$$
          \sum_{i\sim l}\|R_i-R_l\|^2\le C/m ,
$$
因为各测试的格边能量一致有界且每次转角含 $m^{-1/2}$。用[转动后的读数](charge-entropy.md#一逐块旋转的对数能量)，有
$$
           1\ge\langle U^*P U\rangle
                   =\nu(e^{W_R-W})\ge\exp(-C/m).
$$
此处 $W$ 不带参数时表示原横向作用，$d\nu=e^W|C^{1/2}\psi|^2d\sigma/\lambda_q$。最后一步对每条横边使用 $\nu$ 在交换两端的空间反射下不变，故二点矩阵对称。$R_i^{\mathsf T}R_l-I$ 的对称部分为 $-(R_i-R_l)^{\mathsf T}(R_i-R_l)/2$，从而 $\nu(W_R-W)\ge-C/m$，再用 Jensen 即可。

故 $\|(1-P^n)U\psi\|^2\le C n/m$，用的是 $0\le P\le1$ 在总荷 $q$ 上的限制。由右向左依次去掉各时间幂即得 (1)。在[临界 Wick 反设所选的尺度](charge-dilute.md#四从-wick-反设选取尺度)，$l\asymp\sqrt L$ 时 $m/L^{1/3}\to\infty$，故包括 $O(L^{1/3})$ 的时间间隔。
