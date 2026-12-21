# 固定一张半径表降温的定量增益

用[长波读数](radius.md)的 $\nu_e,p,r,c$，允许 $N=2$。在 $\beta$ 抽取平面半径，此后只把条件圆周图的边强改为 $t r_i r_j$，$t$ 可以变化。对应的整数电流协方差记为 $K_{t,r}$，全格取齐向边界。定义
$$
    D(t)=\mathbb E_{\nu_e}\left[
         r_0 r_{\mathbf e_1}
          \langle\cos(\theta_0-\theta_{\mathbf e_1})\rangle^+_{t,r}
                                  \right],\qquad
    B(t)=\int_\beta^t\frac{ds}{s^2 D(s)} .
$$
$\mathbf e_1$ 是空间单位格轴，$D$ 不随选择哪一条轴改变。以下为研究证明，待复核。

## 结论

对于 $t\ge\beta$ 和任一实光滑紧支测试 $u$，其边中点采样仍写作 $b^R$。在原半径律下，
$$
 \boxed{\quad
      R^{-3} K_{t,r}[b^R]\ \ge\
          \frac{c}{1-c B(t)}\|\mathsf P u\|_2^2-o_{\Pr}(1).
       \quad}                                                       \tag{1}
$$
记号意为低于右侧主项任一固定正量的概率趋零。相同的下界也适用于均值的下极限。$D(t)$ 非降，
$$
   0< D(\beta)\le D(t)\le \nu_e(r_0^2)\le1,\qquad c\le\beta D(\beta).
$$
所以 $1-c B(t)\ge\beta/t>0$。第二行上界使得只用原温度下的单点二阶矩也能在 (1) 中给出严格增益。

取 $N\ge3,\ m_*(\beta)>0$，令 $p=0$，即这张平面垂直于磁化。则 $K_{t,r}$ 的上述读数在 $0<t\le\beta$ 时趋零，但对任意 $t>\beta$，
$$
 \boxed{\quad
 R^{-3} K_{t,r}[b^R]\ \ge\
   \rho\sin^2\left(\min\left\{\frac\pi2,\frac{\log(t/\beta)}{12\beta}\right\}\right)
             \|\mathsf P u\|_2^2-o_{\Pr}(1).
        \quad}                                                      \tag{2}
$$
即在固定横向半径上，条件图的刚度从零开始增长的逆温阈值正是 $\beta$。此处的阈值按依概率的大尺度下界定义，不预设 $t>\beta$ 时读数本身已经收敛。

## 在同一张图上比较两个二次型

先取有限格盒，边界角锁到零。对任意一条边 $l=ij$，含通向已固定角的边，记
$$
       d_l(s)=r_i r_j\langle\cos(\theta_i-\theta_j)\rangle^+_{s,r}.
$$
可假设全部 $r_i>0$，原律中这几乎处处成立。坐标逐条编号，$K_s$ 只在本节表示有限图。由[两个方向表的温度微分 (4)–(5)](../../continuity/cumulant.md#增边导数)，
$$
           K_s'\succeq K_s W_s K_s,\qquad
                  (W_s)_{ll}=\frac1{s^2 d_l(s)}
$$
且 $W_s$ 为对角阵。各 $d_l(s)>0$ 由非负展开或 Ginibre 和单边下界。$K_s$ 的核不随 $s$ 改变，因为允许的整数流集合不变，每个允许流均有严格正权。故在共同像上取逆，$-(K_s^{-1})'$ 至少为 $W_s$ 在该空间的压缩。对任意实边表 $b,v$，
$$
 \boxed{\quad
   K_t[b]\ge 2 K_\beta[b,v]-K_\beta[v]
       +\int_\beta^t\sum_l\frac{|(K_\beta v)_l|^2}{s^2 d_l(s)}\,ds .
       \quad}                                                       \tag{3}
$$
这里 $K_\beta[b,v]$ 为极化。事实上以 $K_\beta v$ 试验 $K_t[b]$ 的逆矩阵变分式，再代入上述逆导数界即可。这种先取逆的写法保留了整段的 $K_\beta v$，无需先知道中间温度的长距离响应。

用 Ginibre 知 $d_l(s)$ 关于 $s$ 不减，且上界为 $r_i r_j$。对固定 $b,v$ 先传到无穷盒，等式中用到的每个矩阵元均由紧支旋转的二次导数确定。右端非负和与积分可用 Fatou。于是 (3) 对每一张正半径表上的全格齐向态也成立。$D$ 因此有前述单调性和上下界。以无散测试用接触项减去方差的公式，再平均及使用[原逆温极限 (1)](radius.md#两个读数)，得 $c\le\beta D(\beta)$。

## 恢复长波

给定一份光滑紧支无散场 $w$，记 $v^R$ 为其边中点采样。取 $b=b^R,\ v=v^R$。在 (3) 的和中作 Cauchy，
$$
 R^{-3}\sum_l\frac{|(K_{\beta,r}v^R)_l|^2}{d_l(s)}
       \ge
   \frac{(R^{-3}K_{\beta,r}[v^R])^2}
        {R^{-3}\sum_l d_l(s)(v_l^R)^2}.
$$
只需 $w\ne0$。分母对每个 $s$ 按平移遍历性几乎处处趋于 $D(s)\|w\|_2^2$。由 Fubini 可取几乎所有样本、再几乎所有 $s$。由原逆温极限的极化，对任意子列可进一步取子列使 (3) 中用到的原温度读数均几乎处处收敛。沿此子列再用 Fatou，得到左边 $R^{-3} K_{t,r}[b^R]$ 的下极限至少为
$$
        2c(u,w)-c(1-cB(t))\|w\|_2^2 .
$$
对可数个 $w$ 同时用这一论证。光滑紧支无散场在无散的 $L^2$ 子空间中稠密，例如先在 Fourier 侧光滑化并避开零点作无散投影，再在物理空间截断所得 Schwartz 向量势后取旋度。取上确界即得 (1)，$c=0$ 直接用非负性。

也可只增加空间中部分区域的边强。设 $t_l=t(l^*/R)$，$l^*$ 是格边中点，$t$ 是在有限个长方体上分段常数、外面为常数的函数，$\beta\le t\le T$。记对应齐向图的二次型为 $K_{t(\cdot),r}$。则下界为
$$
 \begin{aligned}
  R^{-3}K_{t(\cdot),r}[b^R]\ge
   \sup_{\operatorname{div} w=0}
     \left\{2c(u,w)-c\|w\|_2^2+
                c^2\int B(t(x))|w(x)|^2\,dx\right\}
                         -o_{\Pr}(1).
 \end{aligned}                                                       \tag{4}
$$
确实，让每条边在 $s$ 到达 $t_l$ 时停止改变。在 (3) 的积分中只保留 $t_l\ge s$ 的边，分母的 $d_l$ 可用所有边都变到 $s$ 时的读数作上界。为在一片 $E$ 内用 Cauchy，将与 $K_{\beta,r}v^R$ 配对的 $v^R$ 换成 $\mathbf1_E v^R$。这不是无散测试，但由 (1) 所引原温度的全向量场极限，配对除以 $R^3$ 后趋于 $c\int_E |w|^2$，因为另一侧 $w$ 无散。分片不光滑可用平滑逼近和 $K_{\beta,r}\preceq\beta I$，界面上的格边数是 $O(R^2)$ 于测试支撑内。在每一片上分别估计后相加即得 (4)。缩小增加的区域无需支付该区域边界上的代价。

## 垂直平面的阈值

在所选平面中取 $X,Y$ 两轴，在平面外取磁化方向 $Z$。令 $e_\phi=e_X\sin\phi+e_Z\cos\phi$。记纯态 $\nu_{e_\phi}$ 的半径为 $r(\phi)$。由[平方振幅的单调耦合 (2)](../../phase-diagram/rotation.md#一　结论)，可以同时实现这些记录使得对 $0\le\phi\le\psi\le\pi/2$，
$$
       r_i(\phi)^2\le r_i(\psi)^2
                        \le e^{12\beta(\psi-\phi)} r_i(\phi)^2 .
$$
其中只动 $X,Z$ 方向，$Y$ 的平方保持不动。在 $\psi-\phi\le\log(t/s)/(12\beta)$、$t\ge s$ 时逐边有 $t r_i(\phi)r_j(\phi)\ge s r_i(\psi)r_j(\psi)$。因此按[圆周曲率的 Rayleigh 单调性](../../lee/phase/rayleigh.md#任意偏移的比较)，
$$
             K_{t,r(\phi)}\succeq K_{s,r(\psi)} .
$$
取 $s=\beta,\phi=0$ 得 (2)，反向的零结论直接由 $K_{t,r(0)}\preceq K_{\beta,r(0)}$ 及 [原逆温极限](radius.md) 得到。也可以用部分温差先转动，再用 (1) 取得额外增益。

以上给的是原自旋所产生的随机环境，不需要为任意平稳随机圆周模型预设刚度极限。特别地，若 $\beta$ 有序而 $\theta>\beta$ 无序且 $\rho_*(\theta)=0$，则在实际 $\theta$ 的半径上读数趋零，而在原温度**任意固定磁化方向**的半径上，同一 $K_\theta$ 测试对非零无散场都有严格正的下界。还须比较两种真实环境，尚不能排除这样的下降。
