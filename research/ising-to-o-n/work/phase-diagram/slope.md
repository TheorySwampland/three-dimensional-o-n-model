# Q1　单点平方振幅的响应比和条件平均判据

设 $\alpha<\theta$ 位于正紧区间 $J$ 内，$\Delta=\theta-\alpha$。以 $X$ 为固定观察轴，在两侧真实平移遍历态中记 $q_i=X_i^2,\ q'_i=(X'_i)^2$。取任意耦合，允许只对每个有限盒分别耦合两侧的盒内边缘。下文给出一个比逐点振幅序弱的充分条件。

**定理。** 记 $t=(\alpha+\theta)/2$，$\Lambda$ 为立方盒。对 $0\le s\le1$ 置
$$
  v_i(s)=(1-s)t q_i+s\theta q'_i,\qquad
  \mathcal F_{i,s}=\sigma\big(v_j(s):j\in\Lambda\setminus\{i\}\big).
$$
存在 $c=c(J)>0$，若沿一列增长盒可以做到每点及几乎处处的 $s$ 都有
$$
  \boxed{\quad
  \mathbb E[(q_i-q'_i)_+\mid\mathcal F_{i,s}]
                 \le c\Delta\,\mathbb E[q_i\mid\mathcal F_{i,s}]
                 \quad\text{几乎处处},\quad}                        \tag{1}
$$
则原纯态方向取与 $X$ 正交时有
$$
        m_\theta\ge\sqrt{\alpha/\theta}\,m_\alpha
           \sin\left(\min\left\{\frac\pi2,
                   \frac{\log(t/\alpha)}{12\alpha}\right\}\right).   \tag{2}
$$
这里 $m_\beta=m_*(\beta)$。也可从原本就沿 $X$ 的纯态出发，在该态的耦合满足 (1) 时有 $m_\theta\ge\sqrt{t/\theta}\,m_\alpha$。当然在 (1) 中可以改成给定其它位置的全部两侧记录，再用塔性质。整格耦合下也可以直接给定两侧除本点外的所有记录。

## 一　整个单点区间的导数上下界

固定 $B\ge\max(1,\sup J)$，在盒内用振幅 $z_i=\sqrt{v_i}\in[0,\sqrt B]$，近邻符号耦合 $z_i z_j$。每条出盒边用固定的外振幅 $\sqrt B$ 和正符号。令
$$
      F(v)=|\Lambda|^{-1}\sum_{x\in\Lambda}
                               z_x\langle\sigma_x\rangle .
$$
本点振幅的任意变号由本点符号变号消去，故 $F$ 对 $v_i$ 在闭区间光滑。对固定其它振幅，存在 $D_i(v_{\ne i})\ge0$，使
$$
   \boxed{\qquad D_i(v_{\ne i})\le\partial_{v_i}F(v)
                          \le C_B D_i(v_{\ne i}),\quad 0\le v_i\le B .
      \qquad}                                                       \tag{3}
$$
可直接取 $D_i$ 为单点区间上导数最小值。零导数情形上下界同时为零。[小振幅估计](trim.md)只使用从小到大的单向比较。这里还需证明导数在 $v_i=0$ 不会比其余位置低任意倍。

### 单个星形的缺陷

对普通零场铁磁符号图，给特殊点 $i$ 至多六条边，耦合为 $z c_j$，$0\le z\le\sqrt B$，$0\le c_j\le2\sqrt B$，其它边不依赖 $z$。允许平行边。写 $Z_\emptyset(z)$ 为按独立均匀符号取期望的配分，$Z_{ip}(z)$ 为另插入 $\sigma_i\sigma_p$ 的未归一化和，写 $Z_*$ 和 $\langle\cdot\rangle_*$ 为去掉 $i$ 后的配分和均值。则
$$
 Z_\emptyset(z)\asymp_B Z_*,\qquad
 Z_{ip}(z)\asymp_B z Z_* \sum_{j} c_j\langle\sigma_p\sigma_j\rangle_*
                                      \quad (p\ne i).             \tag{4}
$$
若 $p=i$，直接用第一式。第一式比较星上指数即可。第二式提出所有 $\cosh(zc_j)$，再对入射边的奇数子集 $S$ 求和。单边项由 $\tanh(z c_j)\ge c(B)z c_j$ 给下界。任一奇子集项用
$$
   \left\langle\sigma_p\prod_{j\in S}\sigma_j\right\rangle_*
                            \le\sum_{j\in S}\langle\sigma_p\sigma_j\rangle_* .
$$
确实按每边 $e^{K\sigma\sigma'}=e^{-K}+2\sinh K\,\mathbf1_{\sigma=\sigma'}$ 展开，给定开边后各连通分量独立公平着色。左侧非零时含 $p$ 的分量须另含至少一枚 $S$ 标签。对右侧第 $j$ 项保留相应 $\tanh(zc_j)\le zc_j$，其余因子至多一，奇子集数有界，得到上界。

### 双副本中的两块

将外部正号改成公共零场点 $g$，把观测改成 $\sigma_x\sigma_g$。微分 $z_i$，显式项是 $\langle\sigma_i\sigma_g\rangle$，由 (4) 比得它与 $z_i$ 乘不依赖 $z_i$ 的非负数双向可比。其余各项在求和、除体积前为
$$
       z_x z_j\operatorname{Cov}(\sigma_x\sigma_g,\sigma_i\sigma_j),
                  \qquad j\sim i,\quad z_g=\sqrt B .                \tag{5}
$$
在协方差乘配分平方后用两份符号差的乘积除二。固定两份符号相同或相反的点集划分，第二份由第一份确定。只有 $x,g$ 分属两块且 $i,j$ 分属两块才有贡献。此时两份作用之和在跨块边抵消，块内耦合加倍。观测差的乘积正比于 $\sigma_x\sigma_g\sigma_i\sigma_j$，所以每一块都是插入两标签的普通零场和，均非负。

含 $i$ 的块中第二标签是 $x$ 或 $g$。若 $x\ne i$，由 (4) 这一块给出一个 $z_i$ 因子。若 $x=i$，两枚标签消去，(5) 的显式 $z_x$ 给这个因子。另一块不依赖 $z_i$。于是全部非负项均与 $z_i$ 乘不依赖 $z_i$ 的数双向可比，常数只依赖 $B$。配分平方的单点变动比也由 (4) 一致控制，除以 $2z_i$，再由连续性送到零，证明 (3)。

## 二　只看条件平均

设 $W_i=\theta q'_i-tq_i$，$W_i^+,W_i^-$ 分别为正负部，$W_i=W_i^+-W_i^-$。直接有
$$
   W_i^+-C_B W_i^-\ge
                   (\theta-t) q_i-C_B\theta(q_i-q'_i)_+ .
$$
由 (3) 得
$$
     \frac d{ds}\mathbb E F(v(s))\ge
           \sum_i\mathbb E[D_i(v_{\ne i}(s))(W_i^+-C_B W_i^-)] .     \tag{6}
$$
因此 (1) 取 $c=1/(2C_B B)$ 即足以使导数非负。也可直接要求条件期望 $\mathbb E[W_i^+-C_B W_i^-\mid\mathcal F_{i,s}]\ge0$。

在两端，$F$ 为相应正边界读数乘 $\sqrt t$ 或 $\sqrt\theta$。固定外振幅换算后可能大于一，由[正边界极限](trim.md#一条件正边界读数)，放大外振幅不改变极限。对 (6) 积分，取盒极限，有
$$
       \sqrt\theta\,m_\theta
              \ge \sqrt t\,\mathbb E M_0(t,\sqrt q).
$$
对纯横向原态用[转动比较 (6)](rotation.md)，对纵向原态只用符号的温度单调性和[恢复公式](trim.md)，即证。事实上盒平均只用到边缘律，耦合本身不用平稳。

式 (6) 也给必要条件。若重入，原态取纯横向，则任何这类耦合均满足
$$
   \liminf_{L\to\infty}
       \int_0^1\sum_i\mathbb E\!\left[
          D_i(v_{\ne i}(s))(C_B W_i^--W_i^+)\right]ds
    \ \ge\ \sqrt\alpha\,m_\alpha
       \sin\left(\min\left\{\frac\pi2,\frac{\log(t/\alpha)}{12\alpha}\right\}\right).
$$
单点边缘虽有随机序，(1) 中还含其它位置的信息，右端的正量不能由逐点无条件耦合排除。
