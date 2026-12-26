# 单圈总时间的末尺度矩与二荷 Wick 误差

**研究推导，待复核。** 三维最近邻自由 XY，$\beta=\beta_\chi$。记 $K(x)=\langle z_0^2\bar z_x^2\rangle$，$Y_s=\sum_{Q_s}K$。这里全程不用二荷盒和的增长假设，也不用格距极限。取[有限桥的任意集合矩 (3)](../../large-charge/finitebridge.md#结论)的包络，
$$
   b(s)=s^{-3/2}\max_{0\le j\le l}
             2^{-(l-j)/4}\,2^{3j/2}\sqrt{K(2^j e_1)},\qquad
   l=\lfloor\log_2 s\rfloor .
$$
给定任意非空有限集合 $F$，$s=\lceil |F|^{1/3}\rceil$。用
$$
      V_s=s^{3/2}b(s),\qquad m_s=s^3 b(s),\qquad
      H_s=(s^3 Y_s)^{1/2},\qquad u_s=m_s/H_s=V_s/\sqrt{Y_s}.
$$
由[位置比较](../../large-charge/finitebridge.md#在最长边断开欧拉路)，$u_s\lesssim1$，$b(\cdot)$ 在固定倍率内可比。允许任意有限子图且边强在 $[0,\beta_\chi]$，亦可先将平方半径改为任意 $q\in[0,1]$，外腿带实际振幅。实际图上的二荷核记为 $K_q(i,j)$。上界中的 $b,Y$ 始终由原全格取得。

在[条件真空](soup.md)内取圈 $\gamma$ 的实际时间 $\ell_\gamma=\sum_{x\in F}T^\gamma_x$，记 $S_p=\sum_\gamma\ell_\gamma^p$，$s_p=\mathbb E^\circ S_p$。有
$$
 \boxed{\quad
       s_2=\tfrac12\sum_{x,y\in F}K_q(x,y)\lesssim H_s^2,\qquad
       s_p\le (Cp)^{Cp}m_s^p\quad(p\ge3).
 \quad}                                                            \tag{1}
$$

并且
$$
             \boxed{\qquad
          \operatorname{Var} S_2\le s_4\lesssim m_s^4.
                 \qquad}                                         \tag{2}
$$
对 $k\ge2$，给 $2k$ 个位置各取相应的 $z_x^2$ 或 $\bar z_x^2$，写 $M_{2k}$ 为真实矩，$\mathcal W_{2k}$ 为以 $K_q$ 作协方差、只接异号的 Wick 和。则
$$
  \boxed{\qquad
     \sum_{x_1,\ldots,x_{2k}\in F}
                     |M_{2k}-\mathcal W_{2k}|
            \le (Ck)^{Ck}m_s^4 H_s^{2k-4}.
        \qquad}                                                    \tag{3}
$$
对 $k=2$ 这是[四标记](quad.md)中累积量的绝对和界，能保留末尺度的全部四个 $m_s$。

## 沿圈的颜色

实际向量写作 $(X,Y)$。每个二次标记用 $2\times2$ 对称矩阵 $A$，表示 $(X,Y)A(X,Y)^\mathsf T$。给每枚标记在指定点的所有圈上取一处时间积分；若圈在该处没有时间，该项给零。每条被标记圈乘
$$
                      \tfrac12\operatorname{tr}(A_1\cdots A_j)
$$
其中的标号按圈上次序。如果原先还有若干一次腿，先按[普通桥与实际时间](../../os/vector/suffix.md#时间密度)在所有配偶分法上求和，余表按条件真空读圈；二次标记也可落在各桥上。桥上按顺序有标记矩阵 $A_1,\ldots,A_l$，两端一次向量 $v,w$，则乘 $\tfrac12 v^\mathsf T A_1\cdots A_l w$，允许 $l=0$。

这一规则可直接用[裸圈行列式](../../non-gaussianity/driven/loop.md#指定圈)验证。在平方半径取 Laplace 变换后，置 $L=\operatorname{diag}m-J/2$，把有标签的二次源矩阵和写为点对角块 $A$。配分乘一次源 $h$ 后变为
$$
     \det(L\otimes I_2-A)^{-1/2}
          \exp\!\left\{\tfrac14 h^\mathsf T
                             (L\otimes I_2-A)^{-1} h\right\}.
$$
在零源取各标签一次导数。逆阵展开给有序开段，$\log\det$ 展开给循环有序段，每段的标量部分都是 $L^{-1}$。反变换就是在各时间切口接合，Jacobian 一。无二次标记的圈给真空配分。多个标记同点时仍按标签切开，零步圈在内。先取充分大的实 $m$，逐阶的裸时间积分收敛，除回配分后的等式按连续性用于任意正表。零半径直接去掉。

取
$$
      A_\pm=(1,\pm\mathrm i)^\mathsf T(1,\pm\mathrm i)
$$
得到 $z^2,\bar z^2$。一条圈的收缩只在正负循环交替时非零，值 $2^{j-1}$，因此全为非负。一个普通桥的两端若也取一次复腿，收缩的绝对值至多 $2^l$。

另取 $A=\operatorname{diag}(1,-1)$，得到 $D_x=X_x^2-Y_x^2$。每圈偶数次收缩为一，奇数次为零。故 $\langle\prod D_{x_i}\rangle$ 支配同一圈上偶数个全体标记的时间积分。这也说明整份 $D$ 场可由每圈独立给一枚公平符号 $\epsilon_\gamma$ 后取 $\sum_\gamma\epsilon_\gamma T^\gamma$ 得到。各点合计时间有界，所以各阶矩确定该有限维分布。

## 对同一枚圈作分格

二阶式来自[无根圈的二切口](soup.md#硬删除和真正的首次触及)，行和由全格位置比较，以最靠近根的 $|F|$ 个点为上界即得。对偶数 $p\ge4$，沿用[格盒分割](../../large-charge/finitebridge.md#任意集合)。先取大整数 $B=\lceil C_1 p^{C_2}\rceil$，$s\ge 2 B$，把 $F$ 按边长 $a=\lfloor s/B\rfloor$ 的半开格盒分为 $F_j$。在任意一枚圈上按 $T^\gamma_i/\ell_\gamma$ 对 $F$ 抽 $p$ 个独立位置。若有一对相距小于 $a$ 的概率不低于 $1/2$，某格盒内时间至少为 $\ell_\gamma/(C p^2)$。否则 $\ell_\gamma^p$ 至多为相距均不小于 $a$ 的有序位置组的时间乘积和的两倍。

后一部分在期望中对每组用上节的 $D$ 矩。展开成各号的二荷，用 Ginibre 放大到全格，再以[双荷的隔离界 (4)](../../large-charge/finitebridge.md#在最长边断开欧拉路)上盖；可在全部标记远方另加同址的两枚反号普通腿。得每组至多 $(Cp)^{Cp} b(a)^p$。用 $b(a)\lesssim B^{7/4}b(s)$，故
$$
        s_p(F)\le (C p^2)^p\sum_j s_p(F_j)+(Cp)^{Cp}m_s^p .
$$
对 $s_j=\lceil |F_j|^{1/3}\rceil$ 的非空子盒有
$$
            \sum_j (m_{s_j}/m_s)^p
                 \le C^p\sum_j(s_j/s)^{5p/4}
                 \le 8 C^p B^{3-5p/4}.
$$

三阶时用同一分格。分离组部分，依旧先固定一枚圈。其有序三份时间积和由
$$
             \ell_\gamma\,A_\gamma,\qquad
           A_\gamma=\sum_{\substack{x,y\in F\\r_{xy}\ge a}}
                                T_x^\gamma T_y^\gamma
$$
控制。因 $A_\gamma\le\ell_\gamma^2$，用 Cauchy 后至多为
$$
          \left(\mathbb E^\circ\sum_\gamma A_\gamma\right)^{1/2}
                              s_4(F)^{1/2}\lesssim_B m_s^3 ,
$$
第一因子用 $\sum_{r_{xy}\ge a}K_q(x,y)\lesssim_B s^6 b(s)^2$，这里求和仍限于 $F$。因 $5p/4>3$ 也在 $p=3$ 成立，选择 $C_1,C_2$ 足够大，递推系数乘子盒的幂和低于 $1/2$。$s<2B$ 时用 $\sum_\gamma\ell_\gamma\le |F|$ 和 $b(s)\gtrsim s^{-7/4}$ 直接得到。按集合大小归纳，先做偶数阶，再做三阶。更高奇数阶在相邻偶数阶间插值即可。这证得 (1)。

## 不同圈的费用

设 $p_1,\ldots,p_n$ 都为偶数，且至少为二。按不同的有标签圈求和有
$$
     \mathbb E^\circ
       \sum_{\gamma_1,\ldots,\gamma_n\ \text{互异}}
            \prod_i \ell_{\gamma_i}^{p_i}
                 \le \prod_{i:p_i=2} s_2
                       \prod_{i:p_i>2}(Cp_i)^{Cp_i}m_s^{p_i}.      \tag{4}
$$
按[不同圈的配分比](../../non-gaussianity/insert/compensation.md#仅在条件-xy-图中读一个正概率)依次读，在余表上对 $p_i=2$ 用 Ginibre，对其它项用 (1)。两项同为二时给 $\mathbb E S_2^2\le s_2^2+s_4$，即 (2)。

在 $2k$ 个复二次标记的展开中，若有一枚圈带至少四个，按 (4) 对位置求和至多为 $(Ck)^{Ck}m_s^4 H_s^{2k-4}$，其中已计圈组分法及颜色因子，使用 $m_s\lesssim H_s$。若全部为两标记圈，每一固定异号匹配的贡献逐位置**不超过**相应 Wick 项，因前面读过的圈只使余表的 $K$ 减小。其非负差对全部位置求和为
$$
           2^k\left[s_2^k-
               \mathbb E^\circ
                    \sum_{\gamma_1,\ldots,\gamma_k\ \text{互异}}
                           \prod_i\ell_{\gamma_i}^2\right].
$$
将第一项换成 $\mathbb E S_2^k$ 只会放大，余下正是至少一枚圈重复出现的部分，每项有一枚至少四次幂。按 (4) 又是同一上界，证得 (3)。

特别地，单实轴二荷窗 $D(F)=\sum_{x\in F}D_x$ 还有
$$
  \langle D(F)^4\rangle-3\langle D(F)^2\rangle^2
              =3\operatorname{Var} S_2-2s_4.
$$
由 (2) 右端在 $[-2s_4,s_4]$ 内。这里未规定其符号。
