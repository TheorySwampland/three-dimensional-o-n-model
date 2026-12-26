# 有符号磁场的行列式与冻结距离的幂次

研究推导，待复核。有限零场铁磁单位球面图，任意整数 $N\ge2$。记 $\mu$ 为自旋律，$X$ 为一根实轴。对非负有限表 $f_1,\ldots,f_m$，写
$$
 X_j=\sum_x f_j(x) X\cdot s_x,\qquad
 G_{ij}=\mu(X_iX_j),\qquad R_{ij}=\sqrt{G_{ij}},\qquad
 \rho=\|R\|_{\rm op}.
$$
$R$ 逐项开根。表可以重叠，也可以重复。以下结论同样适用于有限零场图的局部弱极限。

## 结论

取 $m=2n$，任意实数 $w_1,\ldots,w_n$ 和任意子信息 $\mathcal F$，允许辅助随机量。令
$$
    D=\sum_{j=1}^n w_j X_j X_{n+j}.
$$
有绝对常数 $c,C>0$ 使
$$
   \boxed{\qquad
       \log\mu\exp\{t(\mu(D\mid\mathcal F)-\mu D)\}
                \le C t^2\rho^4\sum_j w_j^2
          \qquad (|t|\rho^2\max_j|w_j|\le c).
         \qquad}                                                      \tag{1}
$$
下文同时给出线性测试在实轴和虚轴上扣除二阶项的估计。与[两种颜色之差](../doubling/split.md)相比，此处使用的核范数较粗，但只要两窗交矩随尺度编号之差几何衰减便够用。特别地，[无磁化发散点的距离幂次](../doubling/critical.md)中 (1)、(5)、(6) 均可去掉 $N\le4$ 的限制。

## 每张源表可以分别带符号

取 $Y\perp X$，令 $z_j=\sum_x f_j(x)(X+\mathrm iY)\cdot s_x$，
$$
       Z(p,q)=\mu\exp\Big(\sum_j(p_j z_j+q_j\bar z_j)\Big).
$$
用[两荷源无零点及多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，按 $f_j$ 作非负线性代换。取常数项一的逼近式 $Z_0$，它的系数非负，两类总次数平衡，$Z_0(-\mathrm i p,-\mathrm i q)$ 实稳定。取 $d_j$ 不小于第二表相应次数，令
$$
          F(x,y)=\prod_j y_j^{d_j}\,Z_0(x,1/y).
$$
这里 $1/y$ 逐项取倒数。$F$ 是齐次实稳定多项式，因按总次数平衡，$Z_0(x,1/y)=Z_0(-\mathrm i x,\mathrm i/y)$。以 $K_{ij}$ 记 $Z_0$ 的 $p_i q_j$ 系数，沿逼近序列 $K\to 2G$。

固定实 $p,q$，先令 $q_j\ne0$。在 $x$ 方向用标准基 $P_i$，在 $y$ 方向用第 $j$ 个标准基除以 $|q_j|$ 得 $E_j$，记
$$
        e=\sum_j E_j,\quad b=\sum_j\operatorname{sgn}(q_j)E_j,\quad
        a=\sum_i p_i P_i,\qquad
        W_{ij}=\sqrt{|p_i|K_{ij}|q_j|}.
$$
$F(e)>0$，由实稳定性沿 $e$ 双曲，可先用严格正方向再取极限。对任意两个实方向 $u,v$，按 [Helton–Vinnikov 定理，Hanselka 定理 1](https://arxiv.org/pdf/1411.1661#page=1) 有
$$
   \frac{F(r e+s u+t v)}{F(e)}
                    =\det(rI+s A_u+t A_v)
$$
其中两矩阵实对称。各次选取的矩阵可不同，单向本征值表由左边确定。取 $u=a,v=b$，记矩阵为 $A,B$。由于 $F(0,y)=\prod_j y_j^{d_j}$，$B$ 的本征值均为 $\pm1$。因此
$$
      \boxed{\qquad
        Z_0(\lambda p,q)=\det(I+\lambda BA),\qquad
                  B^2=I,\qquad \operatorname{tr}(BA)=p^{\mathsf T}Kq .
           \qquad}                                                    \tag{2}
$$
这里用了 $F(b+\lambda a)/F(b)$，最后一式来自一次系数。$q$ 的符号集中在正交因子 $B$ 中。

## 用混合二阶矩控制同侧矩阵

在 $e$ 处定义双线性型 $\Gamma(u,v)=-D_u D_v\log F(e)$，即上述表示中的 $\operatorname{tr}(A_u A_v)$。若 $u,v$ 都在包含 $e$ 的闭双曲锥中，则 $\Gamma(u,v)\ge0$。事实上进入闭锥等价于相应矩阵半正定，判别只需各自的本征值。非负坐标方向都在此锥中。特别有
$$
        \Gamma(P_i,E_j)=K_{ij}|q_j|.
$$
写 $\preceq$ 为此锥的序。对任意 $c_j>0$，
$$
        P_i\preceq \left(\sum_j K_{ij}|q_j|/c_j\right)
                                       \sum_j c_j E_j.               \tag{3}
$$
确实 $u=\sum_j c_j E_j$ 在开锥中，以 $r e+s u+t P_i$ 的表示将 $A_u$ 合同化为单位阵。化后 $P_i$ 的矩阵半正定，迹等于 $D_{P_i}\log F(u)=\sum_j K_{ij}|q_j|/c_j$，故以迹乘单位阵为上界。对 (3) 用 $\Gamma(\cdot,P_l)$ 再在 $c$ 上取下确界，得
$$
    0\le \Gamma(P_i,P_l)
       \le \left(\sum_j\sqrt{K_{ij}K_{lj}}\,|q_j|\right)^2 .
$$
因而
$$
  \operatorname{tr} A^2 \le \|W W^{\mathsf T}\|_{\rm HS}^2,\qquad
  \operatorname{tr}|A|\le\sum_{i,j}|p_i|K_{ij}|q_j| .               \tag{4}
$$
首式将 $\Gamma(a,a)$ 逐项取绝对值即得。次式把 $a$ 分为正负两方向，在这两方向与 $e$ 的共同表示中用迹范数三角不等式。

此外 $\|A\|_{\rm op}\le\|W\|_{\rm op}^2$。对锥上非负且 $\xi(e)=1$ 的线性泛函 $\xi$ 用 (3)，优化得
$$
      \xi(P_i)\le
       \left(\sum_j\sqrt{K_{ij}|q_j|\xi(E_j)}\right)^2,\qquad
      |\xi(a)|\le \|W\|_{\rm op}^2.
$$
由闭凸锥的对偶判据，$\pm a\preceq\|W\|_{\rm op}^2 e$，即为所述范数界。也可只用三元表示判断锥的凸性，即任意两个锥方向的和仍是锥方向。结合 (2)，$Z(\lambda p,q)$ 在
$|\lambda|\,\|(\sqrt{2|p_i|G_{ij}|q_j|})_{ij}\|_{\rm op}^2<1$
无零点，用 Hurwitz 传极限。源有零坐标时用连续逼近。下文指数矩只需 (4)。

## 线性源的大值和小值

对实 $v$、$\omega=1$ 或 $\mathrm i$，有
$$
 \boxed{\quad
   \left|\mu e^{\omega v^{\mathsf T}X}\right|
     \le\exp\left\{\frac{\omega^2}{2}v^{\mathsf T}Gv
                 +C\sum_i\min\big((\rho v_i)^4,(\rho v_i)^2\big)
             \right\}. \quad}                                         \tag{5}
$$
取 $p=q=v/2$，由平衡性用 (2) 的 $\lambda=\omega^2$。在 $A$ 的本征基中用列向量的 Hadamard 界。若本征值为 $a_l$，则第 $l$ 列的模方为 $1+2\lambda B_{ll}a_l+a_l^2$。写 $\phi(x)=x^2/(1+|x|)$，得
$$
     \log|\det(I+\lambda BA)|
       \le\lambda\operatorname{tr}(BA)+C\operatorname{tr}\phi(A).
$$
确实 $|a_l|\le1$ 时用 $\log(1+x)\le x$，其余列用模长至多 $1+|a_l|$。

设 $\rho>0$，分 $I=\{i:\rho|v_i|\le1\}$ 和 $J=I^c$，只将 $a$ 按 $I,J$ 分为两份，$q$ 保持原值。用这两份和 $e$ 的共同表示得 $A_I,A_J$，其和与 $A$ 同谱。因 $\phi$ 凸，在和的本征基用 Jensen，
$$
         \operatorname{tr}\phi(A)
          \le \tfrac12\operatorname{tr}\phi(2A_I)
             +\tfrac12\operatorname{tr}\phi(2A_J)
          \le 2\operatorname{tr} A_I^2+\operatorname{tr}|A_J|.
$$
对两项分别用 (4)。右端的数值界只读 $K$，故直接写出其 $K\to2G$ 时的估计。$G$ 各行和至多 $\rho^2$，由 $R$ 各行平方和得到。故
$$
   \sum_{i\in J,j}|v_i v_j|G_{ij}\le C\rho^2\sum_{i\in J}v_i^2,
$$
对 $j\in I$ 用 $|v_j|\le|v_i|$，其余用平方和。对首项以 $D_U$ 记对角表 $|v|\mathbf1_U$，需估
$$
   \big\|D_I^{1/2}R(D_I+D_J) R D_I^{1/2}\big\|_{\rm HS}^2.
$$
中间为 $D_I$ 时，展开为四边圈，将四个 $|v|$ 的乘积用四次方的算术平均控制，得上界 $\sum_{i\in I}v_i^4(R^4)_{ii}\le\rho^4\sum_{i\in I}v_i^4$。中间为 $D_J$ 时，取两端算子范数，得上界
$\|D_I\|_{\rm op}^2\rho^4\|D_J\|_{\rm HS}^2\le\rho^2\sum_{i\in J}v_i^2$。合并即得 (5)。若 $\rho=0$ 所有窗恒为零。以上允许最后以连续性放开 $v$ 的零坐标。

## 正负两种平方

由缩放只需 $\rho=1$。取 $Y_j=X_j+\sigma_j X_{n+j}$，$\sigma_j\in\{-1,1\}$ 任意，$V=\mu(YY^{\mathsf T})$ 的绝对行和至多二。给定 $b_j\ge0$，置 $D_b=\operatorname{diag}(\sqrt{b_j})$。对 $\epsilon=\pm1$，以 $\omega^2=\epsilon$，$g$ 为标准独立实高斯表。用 (5)，
$$
 \begin{aligned}
    \mu e^{\epsilon\sum_j b_jY_j^2}
       &=\mathbb E_g\mu e^{\sqrt2\,\omega g^{\mathsf T}D_bY}\\
       &\le\mathbb E_g \exp\left\{\epsilon g^{\mathsf T}D_b V D_b g
                 +C\sum_j\min(b_j^2g_j^4,b_j g_j^2)\right\}.
 \end{aligned}
$$
有限窗自旋有界，交换合法。用 Cauchy–Schwarz 分开两项。若 $\max b_j\le c$ 足够小，首项贡献的对数为
$$
    -\tfrac14\log\det(I-4\epsilon D_b V D_b)
     \le \epsilon\sum_j b_j V_{jj}+C\sum_j b_j^2.
$$
这里 $\operatorname{tr}((D_b V D_b)^2)\le C\sum b_j^2$，由 $2b_i b_j\le b_i^2+b_j^2$ 及绝对行和界。第二项分解为逐点积分，每点用 $e^u-1\le ue^u$，指数以 $g_j^2/4$ 为上界，前因子以 $C b_j^2 g_j^4$ 为上界。故该项的对数至多 $C\sum b_j^2$。于是
$$
      \log\mu e^{\epsilon\sum b_j(Y_j^2-V_{jj})}
                                      \le C\sum b_j^2.
$$
把 $4w_j X_jX_{n+j}$ 写为 $|w_j|$ 乘两种平方之差，取 $\sigma_j=\operatorname{sgn}(w_j)$ 与其相反数，用一次 Cauchy–Schwarz 即得 (1) 的完整二次型版。有限表先传局部弱极限，再用条件 Jensen，得到任意 $\mathcal F$ 的结论。

## 无磁化发散点

取三维最近邻，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$，在唯一平移不变态 $\pi$ 上取记录，平移不变分类只用于识别偶周期极限。沿用[可用尺度及磁窗](../doubling/critical.md#每个尺度区间保留一定比例的尺度)。任取 $n$ 个不同可用尺度，取每层两份允许的确定磁窗。若尺度为 $2^i,2^j$，各窗间 $G$ 至多 $C2^{-|i-j|/2}$，所以 $R$ 绝对行和一致有界。同层指定一对的交矩至少 $c_1>0$。在 (1) 取全一权和充分小的固定负 $t$，得到
$$
    \pi\left\{\sum_{j=1}^n \pi(X_jX_{n+j}\mid\mathcal F)
                          \le c_1 n/2\right\}\le e^{-c_2 n} .
$$
这给出该文 (5) 的全部 $N$ 版本。以下只取一轴或二维投影长度记录，条件方向图仍是 Ising 或圆周。该文[有限截断与逐级合并](../doubling/critical.md#有限截断与逐级合并)用到的条件二点识别、齐向截断和实场幂界对所有有限 $N$ 都成立，故其 (1) 在 $0\le\beta-\gamma\le R^{-800}$ 仍给
$\sup_{|x|_\infty\le R}\|d_\gamma(0,x)\|_q\le C R^{1-\xi}$，某个 $q>1,\xi>0$。再按[任意外界下的有限记录](../doubling/critical.md#任意外界下的有限记录)，在该文 (6) 的相同参数和取值范围内，对于所有有限 $N$ 和 $0<p<3k$，存在 $\eta>0$ 使
$$
     \log\sup_\tau\mathbb E^\tau_{b,h}
         \max_{\substack{x,y\in Q_R\\x\ne y}}
          \left(\frac{r_x r_y}{C^r_{Q_{2R},t}(x,y)}\right)^p
                         \le C_p R\, S^{-\eta},
      \qquad S=(R^{-1}+|b-\beta|+\|h\|_\infty+(\beta-t)_+)^{-1}
$$
对充分大 $S$ 成立，去掉分子时允许 $0<p<k$。此处控制的是重抽方向图的连接代价，尚未推出提高该图逆温后存在正磁化。
