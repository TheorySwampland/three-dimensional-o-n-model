# 在削弱图的最大误差处估计实相位

**条件定理，研究推导待复核。** 采用[固定小剂量 Maxwell 增压](maxwell.md)的原格设定。三维最近邻零场 XY，$\beta_\chi$ 的标准柱曲率一致有界，$R m_{\rm ax}(b)\ge m_0>0$。表 $A$ 在半径 $C_0 L$ 的物理盒内，$R(LR)^k\|\Delta^k A\|_\infty\le C_0$ 对 $0\le k\le2$ 成立，$L\ge1$。允许任意有限自由子图和 $0\le J_e\le b$。写
$$
    \chi_J(t)=\mathbb E_J e^{\mathrm i t(I,A)},\qquad
    V_J=\operatorname{Var}_J(I,A).
$$
实角的配分比 $\chi_J(t)$ 始终严格正。存在只依赖上述共同常数的 $t_0>0$，使
$$
       \boxed{\quad
          0\le \log\chi_J(t)+t^2 V_J/2
                 \le C t^4/L,\qquad |t|\le t_0 .
             \quad}                                                   \tag{1}
$$
这也适用于全格自由态和任一已有的连续极限。对较大的实相位还得到
$$
       \boxed{\quad
          0\le\log\chi_J(t)+t^2 V_J/2
                          \le C |t|^3,\qquad t_0\le |t|\le c L .
             \quad}                                                   \tag{2}
$$
因此任意 $|t|=o(L)$ 的实角在长波方向都有相对尺度 $o(t^2 L)$ 的误差，包括跨过实指数增压的磁质量阈值以后。此处的 $t$ 乘的是 $\mathrm i(I,A)$。

## 一条圈能删去多少方差

用[按直径局部减常数](reach.md#一张慢变表的方差)的 $w_\gamma=w_\gamma(A)$。对任意物理单位格盒 $Q$，
$$
              \int_{\gamma\cap Q\ne\varnothing} w_\gamma^2\,d\nu_J
                                                             \le C/L^2.
                                                                         \tag{3}
$$
确实每个二进档 $d$ 的圈若碰 $Q$ 就全在其 $O(d)$ 邻域。$d<L$ 时一张局部表足够，$d\ge L$ 时用原表。[分档估计 (5)](reach.md#一张慢变表的方差)给每档至多 $C d^8 e^{-c d}/L^2$，$d=1$ 档包括所有更小圈。

把触及一组点 $B$ 的任意边强度降低到 $J'\le J$，其余不变。则
$$
       0\le V_J-V_{J'}\le
          \int_{\gamma\cap B\ne\varnothing} w_\gamma^2\,d\nu_J .
                                                                         \tag{4}
$$
第一步用相位曲率单调。第二步对所有不触及 $B$ 的闭圈，用[单圈抽取公式 (2)](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)。这些圈的显式步权没有被改变，而其余图配分比 $Z_{J^p}/Z_J$ 随任何边耦合增加都不增，因为对数导数为
$p_x p_y\langle\cos\nabla_e\theta\rangle_{J^p}-\langle\cos\nabla_e\theta\rangle_J\le0$。故这些圈在 $J'$ 下的计数均值不小于原值。

特别地，抽一条给定的圈 $\gamma$，在抽取积分里的削弱图 $J^p$ 满足
$$
         0\le V_J-V_{J^p}
              \le C\min\big(L,(1+\operatorname{diam}\gamma)^3/L^2\big)
              \le C'(1+\operatorname{diam}\gamma).                    \tag{5}
$$
这里用总方差 $O(L)$ 和一条圈所在盒所需的单位格盒数。另由[各档四次积分](maxwell.md#以直径局部减常数)，有 $\lambda>0$ 使
$$
        \sup_J\int w_\gamma^4 e^{\lambda\operatorname{diam}\gamma}
                                                      d\nu_J\le C/L. \tag{6}
$$
只在各档的 $d^{11/2}e^{-cd/4}$ 上再付 $e^{2\lambda d}$，取 $\lambda$ 小即可。

## 在同一有限图内取最大值

固定格距、$L$、测试及有限图，令
$$
            E_J(t)=\log\chi_J(t)+t^2 V_J/2,\qquad
            E(t)=\max_{0\le J_e\le b} E_J(t).
$$
由[对向扭转 (1)](../../../ising-to-o-n/work/walsh/finite/opposite.md#任意相位)有 $E_J(t)\ge0$。$E(0)=0$。对每个固定有限图，$E_J$ 和其一阶导数关于参数连续，$\chi_J$ 在实轴紧段与耦合盒的乘积上有正下界。因此 $E$ 在实紧段 Lipschitz，在可微点其导数可用任意一个当前最大图计算。

在实 $t\ge0$，把[单圈微分 (3)](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)改用实相位，或在乘积中对每个余弦逐次微分再抽圈，
$$
        E'_J(t)=\int \left[
                t w_\gamma^2-w_\gamma\sin(tw_\gamma)
                              \frac{\chi_{J^p}(t)}{\chi_J(t)}
                                 \right] d\omega_J(\gamma,p).
$$
$d\omega_J$ 的圈边缘就是 $d\nu_J$。这里没有将任意实角下的单圈余弦积当成正测度。记括号内的配分比为 $r$。由[实角的增边比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md)，$r\ge1$。若 $J$ 为当前最大图，$E_{J^p}(t)\le E_J(t)$，所以还有
$$
                1\le r\le
            \exp\{t^2(V_J-V_{J^p})/2\}
               \le\exp\{C t^2(1+\operatorname{diam}\gamma)\}.
$$
正是在最大图上才有这个方向的上界。因 $r\ge1$，
$$
      t w_\gamma^2-r w_\gamma\sin(tw_\gamma)
                     \le r\big(t w_\gamma^2-w_\gamma\sin(tw_\gamma)\big)
                     \le C r\, t^3 w_\gamma^4.
$$
取 $C t_0^2<\lambda$，由 (6) 得 $E'(t)\le C t^3/L$ 几乎处处于 $[0,t_0]$，积分后得 (1)。最大值只在本有限图内使用，常数不依赖图的大小。

## 实角可切到自身的小剂量尺度

给 $t_0\le |t|\le cL$，取 $d=\alpha L/|t|$，$\alpha>0$ 固定充分小，$c$ 更小，使 $1\le d\le L$。以边长 $\lceil dR\rceil$ 的立方网切断不同胞之间的边，得 $J'$。由[实角比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md)，
$$
               E_J(t)\le E_{J'}(t)+t^2(V_J-V_{J'})/2 .
$$
可选网格平移使
$$
                           V_J-V_{J'}\le C L/d .
$$
确实按 (4) 只担心触到切边端点的原圈。若均匀平均网格原点，每条圈命中这些点的概率至多 $C\min(1,(1+\operatorname{diam}\gamma)/d)$。按[单圈二次矩的各档求和](reach.md#一张慢变表的方差)，原圈的 $w_\gamma^2(1+\operatorname{diam}\gamma)$ 积分至多 $C L$，故有上述平移。

每胞中将 $A$ 各分量减去该胞中心值，常向量无贡献。这张表除以 $d/L$ 后，在该胞及稍外满足本页关于尺度 $d$ 的测试条件，乘固定放大切口即可。常数与 $d,L,t$ 无关。按 (1) 的统一小剂量条件预先取 $\alpha$ 足够小，使 $|t|d/L=\alpha$ 可用。至多 $C(L/d)^3$ 个有效胞，各自的 $E$ 至多 $C\alpha^4/d$。于是
$$
              E_J(t)\le C (L/d)^3\alpha^4/d+C t^2 L/d
                              \le C(t^4/L+|t|^3).
$$
得 (2)。所有估计先在有限子图，后送自由耗尽及固定 $L,t$ 的格距极限。对 $X$ 使用[连续二点展开](maxwell.md#连续真空的正系数)即有
$$
      \log\mathbb E e^{\mathrm i t X(F(\cdot/L))}
            =-\frac{t^2 a_2 L}{2}\int|\operatorname{curl}F|^2
                         +o(t^2 L)\quad(0<|t|=o(L)).
$$
这里 $F$ 固定。实相位的二次主项在这一范围无需限制 $|t|d(F)$。
