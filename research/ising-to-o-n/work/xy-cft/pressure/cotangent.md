# 一份真实横向路的三荷量控制同簇的场接触

**有限图推导，待复核。** 取[横向开簇合并式](merge.md)的图与记号，加权度和场强有统一上界。$f,g\ge0$，$K=K_h(f,g)>0$。按 $F_A G_A/K$ 取横向 FK 簇 $A$ 及两枚端点，另记 $\mathbb E_\gamma$ 为按真实单色路 $\mu_{fg,h}/K$ 及其余振幅 $p$ 取样的期望。令 $S(\gamma)$ 是访问点集，计两端，$T_i=1-p_i^2$。记
$$
        H_A=\sum_{i\in A}h_i|Y_i|,\qquad
        m_i=\langle X_i\rangle_h,\qquad
        m_i^p=\langle X_i\rangle_{p,h}.
$$
后者在作用和读数中都带 $p$。则
$$
  \boxed{\qquad
     \mathbb E_{fg} H_A
         \le C\,\mathbb E_\gamma\sum_i T_i m_i^p
         \le C\,\mathbb E_\gamma\sum_i T_i m_i .
  \qquad}                                                         \tag{1}
$$
常数只依赖于上述统一上界。特别对 $0\le u,v\le h$ 不要求不交，有
$$
 \boxed{\qquad
   \mathbb E\sum_A U_A V_A H_A
            \le C\int \sum_i T_i m_i^p\,d\mu_{uv,h}
            \le C'\sum_i\langle\cos(3\theta_i)\rangle_h .
 \qquad}                                                           \tag{2}
$$
期望不带下标时不作取簇偏置。(2) 末步仅因 $\mu_{uv,h}\le\mu_{hh,h}$ 及[保留一点的精确式 (2)](marked.md#保留被选格点)
$$
           \int T_i m_i^p\,d\mu_{hh,h}
                             =2\langle\cos(3\theta_i)\rangle_h .
$$

## 只计必经边

在[真实路与开簇的联合抽样](../arm/attach.md#路径给定后的补开)中，两枚端点恰是所抽路端点，路的全部边都开。每一条把两端分开的桥必在这条路中。桥集去掉重复以后是从一端到另一端的任一简单路的子集，故每点至多碰两次，实际路允许重访。由[加权桥长 (6)](merge.md#接触量与桥长)，
$$
      \lambda_{ij}\le \frac{x_i}{r_i}+\frac{x_j}{r_j}
       \quad\Longrightarrow\quad
      \mathbb E_{fg}H_A
              \le4\mathbb E\sum_{i\in S(\gamma)}\frac{x_i}{r_i}.
$$
这里 $r_i=|Y_i|$ 是原图横振幅，$x_i$ 是给定全体 $r$ 后第一色的条件均值。此处的期望使用联合抽样。

给定步列及 $p$，余图另有一份真实 FK 表，其横振幅 $r'_i$ 满足 $r_i^2=T_i+(r'_i)^2$。因此
$$
    a_i=\sqrt{1-r_i^2}=\sqrt{p_i^2-(r'_i)^2}.
$$
两图的第一色条件 Ising 参数完全相同。所以上式中的 $x_i$ 恰为余图的第一色条件均值，给定步列及 $p$ 后均值为 $m_i^p$。$x_i\ge0$，从而
$$
           \mathbb E_{fg}H_A
                   \le 4\mathbb E_\gamma
                          \sum_{i\in S(\gamma)}T_i^{-1/2}m_i^p .    \tag{3}
$$

## 积掉一个振幅

固定步列及除 $i\in S(\gamma)$ 以外的余振幅。记本点的路上接合数为 $l\ge1$。按[余图标记律](../../large-charge/defect.md#三个精确读数)，$q=p_i^2$ 的条件密度正比于 $(1-q)^{l-1}Z_p$。删去 $i$ 得到配分 $Z_\circ$ 及平均 $\langle\,\cdot\,\rangle_\circ$，令
$$
          B=h_i+\sum_j J_{ij}p_j e^{\mathrm i\theta_j},
              \qquad |B|\le M .
$$

对 $i$ 的角积分，得
$$
  \frac{Z_p m_i^p}{Z_\circ}
       =\sum_{k\ge0}\frac{q^{k+1}\eta_k}{2^{2k+1} k!(k+1)!},
          \qquad \eta_k=\langle B^{k+1}\bar B^k\rangle_\circ .
$$
有 $0\le\eta_k\le(k+1)\eta_0 M^{2k}$，其中 $M$ 可取 $h_i+\sum J_{ij}p_j$。事实上对每一项展开 $B,\bar B$。若某个正标签来自常数 $h_i$，抽出这个因子。否则正腿比负腿多，必有一枚正腿接场。先保留这条路，余表放开配偶后模至多一，故付该正腿位置的实际磁化。按 $k+1$ 种选择求和即得。于是
$$
            \tfrac12 q\eta_0\le Z_p m_i^p/Z_\circ\le C_M q\eta_0.
$$
因此在上述条件律中
$$
        \mathbb E[T_i^{-1/2}m_i^p]
                 \le C_M \mathbb E[T_i m_i^p],
$$
因为 $\int_0^1 q(1-q)^{l-3/2}dq$ 与 $\int_0^1 q(1-q)^l dq$ 一致可比，包含 $l=1$。对 (3) 用此式即得 (1)，最后一项用 Ginibre。全程无需出现 $\log(1/T_i)$。

## 对指定区域的应用

令 $D$ 是任意顶点集。在[加权桥长](merge.md#接触量与桥长)中只保留经过 $D$ 的桥，若仅一端在 $D$，只取分子 $x_i r_j+r_i x_j$ 中 $x$ 在 $D$ 上的项。端点的余切也只计 $D$ 内两端。如此所得非负部分乘 $K_h(f,g)$，至多为
$$
                C\int\sum_{i\in D}T_i m_i^p\,d\mu_{fg,h}.
$$
因而三维 $\beta_\chi$ 自由 XY 在非零全格距磁极限下，对[切口三荷的内区](marked.md)取 $D$、$f,g\le h$，该项至多 $C |D|W^3 d_s^2$。此处只对**桥的所在位置**局部化，未限制整簇的几何直径。
