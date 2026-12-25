# 两枚不同段所共同吸收的块给出布朗相交局部时

**研究推导，待复核。** 采用[单段的一阶投影](first.md)的全部假设、取样和记号。取实光滑窗 $h$，紧支在 $\{f>0\}$ 内。为使布朗相交局部时直接出现在式中，先在每个固定 $\delta$ 下取格距共同极限，再令 $\delta\downarrow0$。格距极限处段数 $n$ 仍是随机有限数，条件于 $n$ 后，$L_i$ 是独立的参考布朗桥占用。

## 结论

对 $i<j$ 及 $k\ge2$，置
$$
    b_{ij,k}(h)=\sum_{A:\ i,j\in I_A,\ |I_A|=k} w_A^0(h),\qquad
           c'_k=[z^{k-2}](1-z)^{-3/2}.
$$
用固定非负光滑紧支近似单位 $\eta_\epsilon$，记
$$
       J_{ij}(u)=\lim_{\epsilon\downarrow0}\int u(z)
                 (\eta_\epsilon*L_i)(z)(\eta_\epsilon*L_j)(z)\,dz .
$$
对任意共同极限，随 $\delta\downarrow0$ 有
$$
   \boxed{\qquad
       \sum_{i<j}\left| b_{ij,k}(h)
              -\frac{\delta^2 c'_k}{D^{3/2}}J_{ij}(h/p^3)\right|
                                      \longrightarrow0
                            \quad\text{依概率}.
         \qquad}                                                     \tag{1}
$$
$D=2d_0 n$，$p=G*f$，$n<2$ 时取空和。极限中的非负系数可在固定 $n$ 后取各个集合 $I_A$ 上的块质量和的共同极限。紧性见[段表曲线](segment.md#用共同均匀数放回各段)，或将全部 $n$ 段都指定到 $X$，固定 $n$ 时这份改色只有有限的密度代价。

所用局部时极限在二阶均方存在。事实上每条桥的一次占用密度为 $p(z)^2$，二次占用密度为
$$
               2p(z)G(z-z')p(z').
$$
这是沿时间先后积分两次并把时钟除以 $\alpha$ 后的公式。二次密度在紧区局部平方可积。两条桥独立，故算两种平滑度下的交量内积时，得到两份分别在两个位置卷积过的二次密度之积，乘 $u(z)u(z')$。用局部 $L^2$ 逼近即得所称收敛，与母窗无关。极限为正测度，集中于两条轨迹的公共点。

## 去掉共同的大磁场

令 $u=h/p$，沿用[第一阶的分色资料](first.md#给段的颜色留出一份随机性) $\mathcal B$、$s,t,w,V_X,W_X$ 及 $*$ 上的约定，置 $w_Y=\sqrt{Dt}$。写
$$
      Q_X(a)=\frac{V_X(a)-w m_a}{\sqrt\delta},\qquad
      Q_Y(a)=\frac{V_Y(a)-w_Y m_a}{\sqrt\delta}.
$$
这两份磁读数在 $*$ 上的四阶范数有统一上界，由[最大块外的误差 (6)](first.md#最大块外的误差)及正交磁场的固定阶矩即得。记
$$
       P_\epsilon(Q)(u)=\tfrac12\int u(z)
              [Q(\eta_{\epsilon,z})^2-
                    G(\eta_{\epsilon,z},\eta_{\epsilon,z})]\,dz .
$$
则
$$
 \begin{aligned}
   &\delta D_{XY}(u)\\
     &\quad=
       w V_X(h)-m_h w^2/2-w_Y V_Y(h)+m_h w_Y^2/2\\
     &\qquad\quad+\delta[P_\epsilon(Q_X)(u)-P_\epsilon(Q_Y)(u)]
                    +\delta E_\epsilon,\qquad
        \lim_{\epsilon\downarrow0}\limsup_{\delta\downarrow0}
                   \|E_\epsilon\|_{2,*}=0 .
 \end{aligned}                                                       \tag{2}
$$

为证，在每个固定 $\delta$ 的格距极限下，按[极点公式 (4)](../skew/pole.md#用平方恢复正交磁场再回来恢复平方)，$\delta D_{XY}$ 是两份 $\delta P$ 之差。将第一轴乘最大块号，平方不变。这份带号场为 $w p/\sqrt\delta+Q_X$，展开平方时常数和一次项合成 $w V_X(h)-m_h w^2/2$。剩下的平方可用 $P_\epsilon(Q_X)$ 一致逼近。具体 $Q_X$ 是去掉极点方向的固定高斯场 $X^\perp$ 乘一枚随机符号，再加 $Q_X(f)p$。纯高斯平方项的误差由 $G^2$ 局部可积给出，线性项对固定光滑核在四阶范数收敛，乘上 $Q_X(f)$ 后用 Hölder，最后常数项只需平滑 $p$。不要求 $Q_X(f)$ 或块号独立于 $X^\perp$。这证得 (2)。

再对任意固定 $a$ 满足 $|a|\le C f$，由[分色涨落 (2)](first.md#给段的颜色留出一份随机性)有
$$
      Q_X(a)=Q_X^0(a)+o_{L^2(*)}(1),\qquad
      Q_X^0(a)=\mathbb E[Q_X(a)\mid\mathcal B]
             +\frac{\sqrt\delta}w
                      \sum_i(e_i-s)L_i(a/p).                       \tag{3}
$$
$Q_X^0(a)$ 四阶范数在 $*$ 上有界。事实上和式给定 $\mathcal B$ 后用独立指示的四阶矩，再用 $n\le C/\delta$ 和参考桥时间四阶矩即可。$Y$ 轴同理。固定 $\epsilon$ 足够小，(3) 可取 $a=\eta_{\epsilon,z}$，$z\in\operatorname{supp}h$，所需矩界对这些位置一致。因而在 (2) 的两份 $P_\epsilon$ 中可换成 $Q_X^0,Q_Y^0$，所添误差用任何四阶范数一致有界的读数测试时，积分均为 $o(\delta)$。这由平方差的两因子分别取二、四阶范数再作支配收敛得到。

## 二阶投影

对 $i<j$ 取任意 $\mathcal B$ 可测的 $|a_{ij}|\le1$。设 $e_i^Y$ 为 $Y$ 色指示，在 $*$ 上令
$$
    \zeta_i=\frac{e_i}s-\frac{1-e_i-e_i^Y}{1-s-t},\qquad
    Z=\frac1n\sum_{i<j}a_{ij}\zeta_i\zeta_j ,
$$
在 $*$ 外将 $Z$ 置零。$Z$ 的四阶范数有统一上界，因给定 $\mathcal B$ 后 $\zeta_i$ 独立、中心化且有界，展开四次积时至多四个不同编号可以贡献，系数已除以 $n^4$。又 $\mathbb E[Z\mid\mathcal B,S_Y]=0$，且 $Z$ 给定 $\mathcal B$ 后与任何单个段的颜色读数正交。

在 (2) 中用 $Z$ 测试。左边关于段颜色精确仿射，故积分为零。线性磁读数中用[误差 (3)](first.md#给段的颜色留出一份随机性)将 $V_X,V_Y$ 换成 $W_X,W_Y$，两份平方按 (3) 换，所有 $Y$ 项就都给零。$W_X$ 同 $\zeta_i\zeta_j$ 测试相当于对第 $i,j$ 两枚指示作二阶差再平均其余段，给出
$$
               -\sum_{k\ge2} b_{ij,k}(h)(1-s)^{k-2}.
$$
$P_\epsilon(Q_X^0)$ 中恰有两次交叉乘积，除以二后留一次。故置
$$
        J_{ij}^{\epsilon,*}=\int \frac{h(z)}{p(z)}
              L_i(\eta_{\epsilon,z}/p)L_j(\eta_{\epsilon,z}/p)\,dz ,
$$
有
$$
  \mathbb E_*\frac1n\sum_{i<j}a_{ij}
       \left[-w\sum_{k\ge2} b_{ij,k}(h)(1-s)^{k-2}
                +\frac{\delta^2}{w^2}J_{ij}^{\epsilon,*}\right]
           =o_\epsilon(\delta)+O\!\left(\delta\|E_\epsilon\|_{2,*}\right).
                                                                    \tag{4}
$$
这里第一项对固定 $\epsilon$ 除以 $\delta$ 后趋零，且对全部给定的系数表一致。取每个中括号的符号为 $a_{ij}$，用 $n=O_c(1/\delta)$、$w\ge c$。按局部时的二阶逼近，$J_{ij}^{\epsilon,*}$ 可在依次极限中换成 $J_{ij}(h/p^3)$。确实每对的误差均值由同两条独立参考桥控制，$\delta^2 n^2$ 在 $*$ 上有界。于是
$$
      \lim_{\delta\downarrow0}\mathbb E_*\sum_{i<j}
          \left|\sum_{k\ge2}b_{ij,k}(h)(1-s)^{k-2}
                -\frac{\delta^2}{(D s)^{3/2}}
                         J_{ij}(h/p^3)\right|=0 .
$$

如[一阶系数](first.md#一阶系数)，各编号的幂系数与 $P$ 独立。在 $s$ 靠近一的小区间上积分，再放开 $D$ 的紧截断。对非负 $h$ 用
$\sum_{i<j}b_{ij,k}(h)\le C\binom{k}{2}B_k$
及[总量紧性](segment.md#所见的段数)控制尾部，目标级数的总量由 $\delta^2\sum_{i<j}J_{ij}(h/p^3)$ 的紧性控制。逐项抽取即得 (1)，有号情形可拆成两个非负光滑窗之差。

(1) 中的时间交量只涉及不同编号。即使 $k\ge3$，该式也对其余能接入这两段的编号取了和，未将其识别为三条及更多布朗路径的共同局部时。
