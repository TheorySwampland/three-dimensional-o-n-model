# 任意删边和点剂量之后的独立下界

**研究推导，待复核。** 在[边点同时衰减](marginal.md)的有限零场 XY 上，度数至多 $D$，边强至多 $J_+$，允许零边。初始平方半径 $0<r_i\le1$，边保留比例 $b_e\in[0,1]$，实际时间剂量 $v_i\ge0$。以 $q_*$ 表实际删除后的平方半径。

存在 $C\ge1$ 只依赖 $D,J_+$，可同时取独立变量 $X_i\in[0,1]$，使
$$
 \boxed{\quad
             q_{*,i}\ge r_i X_i\quad(\forall i),\qquad
          \Pr(X_i>s)=(1-s)^C e^{-v_i r_i s}
                                      \quad(0\le s<1).
       \quad}                                                      \tag{1}
$$
即独立的 $\operatorname{Beta}(1,C)$ 与率 $v_i r_i$ 的指数变量取小，零率时只用前者。允许先按末图任意一批指定配对普通桥重称，甚至条件于它们的全部步列及实际时间。此时 $X$ 可以与这些桥的数据独立，(1) 仍成立。

## 继续把边全部删完

在已有末表上继续同样过程，仅把剩下的边全部降至零，不加点剂量。新末表为 $q^0\le q_*$。在初图有向流的真空边表上，记 $m_e$ 为无向边重数，$d_i=\frac12\sum_{e\ni i}m_e$。有如下分布表示。先抽取初图的真空 $m$，给定它，随机量 $R_i=q^0_i/r_i$ 独立，且
$$
            \Pr(R_i>s\mid m)=e^{-a_i s}(1-s)^{d_i},
                 \qquad a_i=v_i r_i,\quad 0\le s<1.                 \tag{2}
$$
这是关于联合分布的构造，无须事先把真空固定在删除过程上。

证明在每个点用 $k_i\ge0$ 对根标签，对实际桥的所有配对求和。由[交换式 (1)](marginal.md#先读一批桥)的无末表版本，右端只留零步桥，因为最终所有边权为零。各个 $k_i>0$ 的点在合计时间 $r_i s_i$ 上多出因子 $k_i s_i^{k_i-1}ds_i$，即 $k_i!$ 种配对乘单纯形体积并除以 $r_i^{k_i}$。因此
$$
     \mathbb E\prod_i R_i^{k_i}
      =\int\frac{Z(r(1-s))}{Z(r)}
                   \prod_{i:k_i>0} k_i s_i^{k_i-1} e^{-a_i s_i}\,ds_i .
$$
积分域为单位立方体，$k_i=0$ 置 $s_i=0$。真空比正好是 $\mathbb E_m\prod_i(1-s_i)^{d_i}$，得 (2)。

## 看过其它余量后仍可统一下界

给定任意其它点的 $R_z$，未读点 $i$ 的 $d_i$ 条件均值一致有界。为证，在已读值 $s_z\in(0,1)$ 处，(2) 的密度为
$$
              e^{-a_z s_z}(1-s_z)^{d_z-1}
                                 \big(d_z+a_z(1-s_z)\big).
$$
另在一处有点质量 $e^{-a_z}$ 当且仅当 $d_z=0$。因此给定这些值以后，真空 $m$ 的新权仍可取为一份减小边强的无向表权，另乘
$$
                 \prod_{z:\,0<s_z<1}(d_z+c_z),
                  \qquad c_z=a_z(1-s_z)\ge0 .
$$
这里 $s_z=1$ 的点直接删除，未读点不乘任何因子。确切地，原边两端的半径中已读者再乘 $\sqrt{1-s_z}$，得到新边强 $K_e\le J_+$。无向表权为
$$
                N_0(m)\prod_e\frac{(K_e/2)^{m_e}}{m_e!},
$$
其中 $N_0$ 数带编号副本的平衡定向。

固定一条边 $e=xy$ 以外的全部重数。若 $m_e=k\ge4$，写 $\widehat m=m-2\delta_e$。由[拆点定向数](../../switch/identity.md#拆点与一次访问)，
$$
                 N_0(m)=2N_0(\widehat m)+2N_{2x-2y}(\widehat m)
                                      \le 4N_0(\widehat m).
$$
在两端各自的额外因子至多增加两倍，因为去掉两根边后两端度数的一半仍至少为一。于是新的条件概率满足
$$
              k(k-1)\Pr(m_e=k)
                      \le 4J_+^2\Pr(m_e=k-2)\qquad(k\ge4).
$$
这个上界同时允许小边强和任意非负 $c_z$。求和得条件二阶下降阶乘矩至多 $6+4J_+^2$。对其余边表取回平均，用度数界就有 $\mathbb E[d_i\mid R_{\rm 已读}]\le C$。

因而对每个未读点，(2) 和 Jensen 给
$$
       \Pr(R_i>s\mid R_{\rm 已读})
           =e^{-a_i s}\,\mathbb E[(1-s)^{d_i}\mid R_{\rm 已读}]
             \ge e^{-a_i s}(1-s)^C .
$$
逐点用同一分位数耦合，便得到 $R_i\ge X_i$，各 $X_i$ 相互独立。再按给定 $R$ 的条件律接回原过程，得 (1)。

## 条件于整组普通桥

给定一组末图桥 $\Gamma$，把[顺序交换式](marginal.md#先读一批桥)用于它们，令 $T_i$ 为合计实际时间，则末图半径的条件律是从 $r-T$ 出发的末表再加回 $T$。对每个固定 $T$ 使用前述耦合，所得下界变量的独立尾为 $(1-s)^C e^{-v_i(r_i-T_i)s}$，故还可用 (1) 的 $X_i$ 在下方耦合。逐点有
$$
           T_i+(r_i-T_i)X_i\ge r_i X_i .
$$
退化到 $r_i=T_i$ 时直接成立。分位数用的独立随机数可取与先读桥独立，证明所述条件版本。

例如，任取 $0<\alpha<1$ 和给定桥后选出的不同点集 $I$，有
$$
 \begin{aligned}
  \Pr\left(\frac{q_{*,i}}{r_i}\le l_i\quad\forall i\in I
                                \,\middle|\,\Gamma\right)
       &\le \prod_{i\in I}\min(1,(C+a_i)l_i),\\
  \mathbb E\left[\prod_{i\in I}\left(\frac{r_i}{q_{*,i}}\right)^\alpha
                                  \,\middle|\,\Gamma\right]
       &\le (1-\alpha)^{-|I|}\prod_{i\in I}(C+a_i)^\alpha .
 \end{aligned}
$$
第一行取 $l_i\ge0$，第二行用 $X_i$ 随机支配 $[0,(C+a_i)^{-1}]$ 上的均匀变量。
