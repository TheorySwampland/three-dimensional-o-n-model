# 真整层预测在一片格点上的逐次揭露

**原格推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。以 $X_j$ 表时间 $j$ 的全部真角，$X=X_0$。给定单层的正转移记作 $A$，范数都用原格概率。令 $F\in L^2$ 只读时间 $\ge R$ 的真自旋，$u(X)=E[F\mid X]$，$R\ge2$ 为整数。以下把面外全部自旋也交给揭露者。揭露的是函数 $u$，这时直接读取 $F$ 和读取 $u$ 是两个不同的实验。

## 给定一部分面和全部面外

以 $\mathbb Z^2$ 表时间零层，$K\subseteq\mathbb Z^2$ 可无限。记
$$
  \mathcal G_K=\sigma(X_j:j\ne0)\vee\sigma(X_i^{(0)}:i\in K),
  \qquad X_i^{(0)}=\theta_{(0,i)}.
$$
取非空有限 $B\subseteq K$，要求 $B$ 在零层中的所有邻点也在 $K$ 中。置
$$
  \begin{aligned}
   u_K&=E[u\mid\mathcal G_K],\\
   m_R(B,K)&=\#\big([-R,R]^2\cap(K-B)\cap(B-K)\big).
  \end{aligned}
$$
其中 $K-B$ 表示所有 $k-b$。则有
$$
    \boxed{\qquad
      \|u_K-u_{K\setminus B}\|_2
              \le C\,\frac{\sqrt{m_R(B,K)}}{R^{3/2}}\|F\|_2 .
      \qquad}                                                      \tag{1}
$$
例如 $B=[0,l_1)\times[0,l_2)$，$K=\{i:i_1\le l_1,\ i_2\le l_2\}$，分子至多 $C\sqrt{l_1 l_2}$。若 $B=\{i\}$，取任一平移不变全序，$K$ 给出所有 $\le i$ 的位置和 $i$ 的四个邻点，则分子有绝对常数界。一次可保留完整的字典序过去。

若在给定 $\mathcal G_{K\setminus B}$ 后独立重抽 $B$ 的真角，将 $u_K$ 看作面片角度的函数，重抽前后之差的二阶范数恰为 (1) 左侧的 $\sqrt2$ 倍。这里没有估计给定零层全部余角后重抽 $B$ 时 $u$ 自身的这个差。若 $K$ 就取全层，(1) 只给出 $C R^{-1/2}$。

## 只靠位置次序作正交

令 $\mathcal H(B,K)$ 由所有 $\mathcal G_K$ 上的二阶可积 $d$ 组成，要求
$$
             E[d\mid\mathcal G_{\mathbb Z^2\setminus B}]=0 .
$$
只要 $B\subseteq K$，下文的估计对 $d\in\mathcal H(B,K)$ 成立。再有邻点条件时，由最近邻 DLR，$\mathcal G_K$ 上的函数对整个 $B$ 外取条件均值，与只给定 $\mathcal G_{K\setminus B}$ 相同。于是 $u_K-u_{K\setminus B}$ 正是 $u$ 在这个空间的正交投影。

记 $\tau_t$ 为把位置加 $t\in\mathbb Z^2$ 的平移。若 $(B+t)\cap(K+s)=\varnothing$ 或 $(B+s)\cap(K+t)=\varnothing$，则 $\tau_t d,\tau_s d$ 正交。事实上前一种情形下第二个函数只读第一个块外的自旋，可以对第一个块条件平均。因而任意支于 $[0,R)^2$ 的非负权 $w_t\le C_0 R^{-2}$ 有
$$
       \left\|\sum_t w_t\tau_{-t}d\right\|_2^2
          \le C_0^2 R^{-2}m_R(B,K)\|d\|_2^2 .                      \tag{2}
$$
只数两种交叠同时发生的位移。

令 $q=E[F\mid X_R]$ 移回零层。由[真整层 Markov 性](../../ising-ii/plane.md)有 $u=A^R q$。按[把远端推回一段](../separated/neighbor.md#把远端推回一段再作平移)的构造，取 $n=\lfloor 3R/4\rfloor$ 和
$$
     D(p)=\frac{\sum_{j=0}^{R-1}e^{-j/R}e^{ijp}}
                {\sum_{j=0}^{R-1}e^{-j/R}},\qquad
     D(p_1)D(p_2)=\sum_t w_t e^{it\cdot p}.
$$
这些 $w_t$ 满足 (2)。由于 $|D(p)|\gtrsim(1+R|p|)^{-1}$ 于 $[-\pi,\pi]$，由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，乘子 $e^{-(R-n)E}/(D(p_1)D(p_2))$ 的算子范数一致有界，$E$ 是 $-\log A$ 的谱参数。将此算子作用于 $q$ 得 $q'$，于是 $u=\sum_t w_t\tau_t A^n q'$。置 $v=A^{n-1}q'$，则
$$
    \|v(X_1)-(Av)(X)\|_2^2
       =\langle q', A^{2n-2}(1-A^2)q'\rangle
       \lesssim R^{-1}\|F\|_2^2.
$$
与 (2) 配对时 $v(X_1)$ 的项严格为零，因为 $X_1$ 在每个平移块之外。故
$$
        |E[\bar d\,u]|\le C R^{-3/2}\sqrt{m_R(B,K)}
                                             \|d\|_2\|F\|_2 .       \tag{3}
$$
这证明 (1)。有界的 $R$ 用平凡界调常数即可。

## 一次真实角变动

取 $B=\{i\}$，$K$ 仍包含其全部面内邻点。可由 $\mathcal G_{K\setminus B}$ 选取任一单角算子 $D_i$，它在 Haar 的 $L^2$ 上范数至多一且消灭常数，要求选择可测。把它作用于 $u$ 的第 $i$ 个角。则
$$
      \big\| E[D_i u\mid\mathcal G_K]\big\|_2
          \lesssim R^{-3/2}\sqrt{m_R(B,K)}\|F\|_2 .                 \tag{4}
$$
事实上给定 $\mathcal G_{K\setminus B}$ 时，其余未读面角与本角独立，本角密度有统一的正下界和有限上界。因此左侧等于 $\|D_i(u_K-u_{K\setminus B})\|_2$，用 (1) 即可。允许取恒等减任意固定转角后除以二，转角可由上述资料选择。把每个 $D_i$ 的目标换为任意固定可分 Hilbert 空间中的 Haar 平方可积函数同样成立，例如可同时给出当前角与独立 Haar 角之间的函数差。

对不有界的角微分，少给出本角，仍有
$$
   \boxed{\qquad
     \big\| E[\partial_i u\mid\mathcal G_{K\setminus B}]\big\|_2
           \lesssim R^{-3/2}\sqrt{m_R(B,K)}\|F\|_2 .
    \qquad}                                                        \tag{5}
$$
在给定 $i$ 以外全部角后分部积分，单点密度的对数导数为
$$
            L_i=\beta_\chi\sum_{y\sim(0,i)}
                           \sin(\theta_y-X_i^{(0)}).
$$
它属于 $\mathcal G_K$，模有界，且在 $\mathcal G_{K\setminus B}$ 下均值为零。于是 (5) 左侧的条件期望为
$-E[L_i(u_K-u_{K\setminus B})\mid\mathcal G_{K\setminus B}]$。微分按[一步角微分 (3)](../smoothing/slit.md#一步条件波动)先在有界 $F$ 上作出，一般 $F$ 可按二阶范数逼近。

特别地，只在负一层作条件平均，保留整个层的任意测试。以 $\|\cdot\|$ 记层空间上的算子范数，对任意**确定**的 $D_i$ 如上，
$$
   \boxed{\qquad
          \|A D_i A^R\|+\|A\partial_i A^R\|\lesssim R^{-3/2}.
          \qquad}                                                 \tag{6}
$$
只须把 (4)–(5) 再投影到 $X_{-1}$ 并取字典序的 $K$。另有整层平方和
$$
       \sum_i\big(\|A D_i A^R q\|_2^2+\|A\partial_i A^R q\|_2^2\big)
                         \lesssim R^{-1}\|q\|_2^2 .                 \tag{7}
$$
确实以 $d_i$ 记 (1) 左侧的差，各取关于 $i$ 的字典序过去及直接邻点，$d_i$ 间除有界度的邻位外都正交。因此在任一有限点集上，
$$
      \sum_i\|d_i\|_2^2
        =E\left[\sum_i\bar d_i
             \left(u-(A^{R-1}q)(X_1)\right)\right]
        \le C R^{-1/2}\|q\|_2\left(\sum_i\|d_i\|_2^2\right)^{1/2}.
$$
再用 (4)–(5) 证明中的逐点比较。式 (6) 对 $A^R$ 的位置换成谱投影 $\mathbf1_{\{-\log A\le 1/R\}}$ 仍成立，因为在这段频带可用范数不超过 $\mathrm e$ 的逆乘子。

## 两枚真实磁点

取 $x,y$ 在时间 $\ge R$ 及 $\le -R$，$a_R=X_R^{\rm box}/R^3$，其中 $X_R^{\rm box}=\sum_{|x|_\infty\le R}G(x)$。设 $u_x(X)=E[z_x\mid X]$，$u_y$ 同样。取 (6) 的确定算子 $D_i$，则
$$
      \big|E[\bar u_y D_i u_x]\big|
          +\big|E[\bar u_y\partial_i u_x]\big|
               \lesssim a_R R^{-3/2} .                             \tag{8}
$$
把两点分别先投影到同侧的 $\lfloor R/2\rfloor$ 层。平方范数由[镜像内积](../separated/plane.md#格点条件预测的全部分离差分)等于两点各自与所取层的反射像的二点，按[轴向比较](../../infrared/scale.md)至多 $C a_R$。在剩余距离上使用 (6) 即得。任意两侧的磁词也可先取同样的镜像范数，再付 $R^{-3/2}$。例如若每侧有两枚距离至少 $c R$ 的点，逐颜色 Wick 给每侧范数 $O_c(a_R)$。

对于有限转角，(8) 比较的是两侧预测在共用真面上的配对与只在一侧预测中改变一个面角后的配对。它仍未给出未经一次转移的整张梯度的同阶估计，也没有把单角变化累计到全域改格距。
