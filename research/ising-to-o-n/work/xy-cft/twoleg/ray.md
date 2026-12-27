# 裂缝沿下室逐点平移与端场的中断

**原格推导，待复核。** 在三维临界最近邻自由 XY 中，假设[横向压退 (1)](../mask/piston.md#两种端面)成立。沿用其中的 $q_+,F,a,a^-,R,d$。用[横裂 (1)](../mask/crack.md#结论)、[有外挂的正壁柱 (5)–(6)](rectangle.md#一段正侧壁与任意端部外挂)与[正转移比值 (7)](../pulserow/double.md#两侧各自保留两个时间参数)。不要求 W。

## 只移一个方向

取 $n$ 为单位长度的格步数。令 $E_{\delta,t}$ 是将[横裂](../mask/crack.md#结论)的 $y$ 中心移到 $t$ 后的一批删键，横裂的 $x$ 右层为 $a^- -\lfloor n\delta\rfloor/n$，$y$ 半宽 $R+1/2$，在 $z$ 方向占整板。$t$ 按格层取整。对每个紧区间 $J\subset(-\infty,1/2)$，有
$$
      \boxed{\qquad
       \inf_{0<\delta<\delta_0}\liminf_{n\to\infty}\,
        \inf_{t\in J} q_+^{-E_{\delta,t}}(F)>0 .
           \qquad}                                                 \tag{1}
$$
这里 $\delta_0$ 可取横裂 (1) 中的值。只在右端与 $d$ 有严格余量时作此逐点结论。

加整张 $x=-L$ 的正盖，$L>d+10$ 固定，得 $q_L$。按[远正壁 (7)](rectangle.md#镜面位置及无限外图)，加盖对 $F$ 的影响在每张带横裂的图上都至多 $C_R e^{-c_R L}$。取 $L$ 充分大，同一个 $F$ 满足
$$
       q_L(F)\longrightarrow0,\qquad
       \liminf_n q_L^{-E_{\delta,0}}(F)\ge c_0/2 .                   \tag{2}
$$
前式直接用[增场的逐值上盖](pillar.md#分离改动的费用)而不付加性误差。反向只要证明 (1) 中的 $q_+$ 换为 $q_L$ 后仍成立，再用逐值上盖即可。

以下在下室 $-L<x<a,\ |z|<R$ 沿 $y$ 正向传递。对 $y\le d$，上沿 $x=a^-$ 的正场处处是 $\beta_\chi$，在 $|y|<R$ 来自指定场，在其它位置来自邻居的硬钉。因此这里有一个横截面固定、四面正壁的齐次下室。在这整段它与上室没有活动连接。记 $S$ 为首值归一的正转移，$\omega$ 为正的单位首向量。$y=d$ 处上室所有资料连同 $y>d$ 全部外图给下室两个终端向量 $b,b_F$，后者另读 $F$。各分界层取两侧半权。按 $\langle\omega,b\rangle=1$ 共同归一后有
$$
           0\le b_F\le b,\qquad
           \langle\omega,b_F\rangle=q_L(F).
$$

横裂右端再向正 $y$ 走一格，其前方只接完整下室，其后方的负无穷端、横裂和这一格给出初向量 $u_\delta\ge0$，归一到 $\langle\omega,u_\delta\rangle=1$。在下室移横裂时它并不改变。于是
$$
  q_L^{-E_{\delta,t}}(F)
    =\frac{\langle u_\delta,S^{k(t)} b_F\rangle}
           {\langle u_\delta,S^{k(t)} b\rangle},\qquad
      k(t)=n(1/2-t)+O(1).                                         \tag{3}
$$
这些等式可先把终端外图取有限，然后以[板内一次比较 (2)](../pulserow/roof.md#只有一对正墙的母图)取极限。对固定 $n$，只用有限多个位置，可以取有限图同时逼近。负无穷端用正核的首向量极限。$u_\delta$ 的定义多走一格，是为了让端层保留普通层内横键，无需把终端负增量当作非负场。

把 $0$ 也加入 $J$，取 $\eta>0$ 使所有 $k(t)>4\eta n$。由正壁柱 (5)–(6)，(3) 分母在两正常数之间，$S^{\lfloor\eta n\rfloor}u_\delta$ 和 $S^{\lfloor\eta n\rfloor}b_F$ 的二阶范数有共同上界。先后留出这两段，在中段用[正转移比值 (7)](../pulserow/double.md#两侧各自保留两个时间参数)的证明，任一位置上分子趋零都会使 $t=0$ 处也趋零。

若随 $\delta_i$ 选出的下极限没有统一正下界，可取 $n_i$ 足够大，令 $t_i\in J$ 处的期望趋零且 (2) 的第二项在 $n_i$ 至少 $c_0/3$。上述反向传递对这列仍成立，矛盾。故得 (1)。

## 终端向量必有稀有分量

仍在同一 $L$。对每个固定 $v>0$ 有
$$
      \boxed{\qquad
      \liminf_n \|S^{\lfloor vn\rfloor} b_F\|_2>0,\qquad
      \langle\omega,S^{\lfloor vn\rfloor}b_F\rangle\to0 .
          \qquad}                                                   \tag{4}
$$
事实上取 $t$ 使 $1/2-t>v+1$，用 (3) 和初向量经剩余时间转移后的范数上界即可。第二项来自 (2)。即使 $F$ 只在上室可读，也得到一份在下室截面真空稀有集上的低能向量。具体地，取 $h_n=S^{\lfloor vn\rfloor} b_F$，在 $\{h_n\le\omega\}$ 上 $h_n^2$ 的积分、在补集上 $\omega^2$ 的积分都至多 $\langle\omega,h_n\rangle$。$n(-\log S)>M$ 的能量尾范数由留出一半时间及正壁柱 (6) 上盖为 $C_v e^{-Mv/3}$。取固定充分大 $M$，投影后在上述补集上的质量仍有严格正下界。

因此在这个截面上还有[单个正能带的近非负实向量 (1)](../mask/pillar.md#传递和结论)，能量尺度用 $n$，对称只取长方形本有的对称。确实该文热对角 (2)–(3) 只须去场后在固定比例时间有柱曲率界，长时间趋于零。这里截面可包含于半宽 $C_L n$ 的正方形，其无场曲率即给所需上界。余下的[正能带提取](../relative/rare.md#由任意稀有低能抽取一个正向量)逐项适用。

## 继续端场时的相反结论

从 $q_+$ 出发，给 $y>d$ 上的 $x=a^-$ 这一层**另外添加**同一 $\beta_\chi$ 纵场，并完整保留这一带通向上室的纵键。记为 $\widehat q$。则对 (1) 的每个 $J$，
$$
       \boxed{\qquad
       \sup_{t\in J,\,0<\delta<\delta_0}
                \widehat q^{-E_{\delta,t}}(F)\longrightarrow0 .
                    \qquad}                                       \tag{5}
$$
仍先加 $x=-L$ 正盖，写 $\widehat q_L$。此时 $u_\delta$ 与 $S$ 均不变，两个终端向量换成 $\widehat b,\widehat b_F$。对每个固定 $\eta>0$ 有逐值上界
$$
                S^{\lfloor\eta n\rfloor}\widehat b\le C_{\eta,L}\omega .
                                                                    \tag{6}
$$

只须把 $y>d$ 上从 $a^-$ 到 $a$ 的纵键全部切掉。下室现在是整根齐次正壁柱。在 $y=d-\lfloor\eta n\rfloor/n$ 的截面，它的真角密度为 $\omega^2$。恢复这些纵键是纯增边，离截面有正距。恢复后同一截面的密度是 $\omega\, S^{\lfloor\eta n\rfloor}\widehat b$。用增边的逐值上盖即得 (6)，与所加边的数目无关。

$\widehat q_L(F)\le C q_+(F)\to0$ 也是增场的逐值上盖。故
$$
        \|S^{\lfloor\eta n\rfloor}\widehat b_F\|_2^2
                  \le C_{\eta,L}\langle\omega,\widehat b_F\rangle
                  \longrightarrow0 .
$$
代入 (3) 得固定 $L$ 时的 (5)。最后用远正壁的加性误差放开 $L$。

这样，(1) 中的正下界在整段端场延续后消失。端场延续和原图的差异只在 $y>d$。对每个固定 $t,\delta$，这处额外正场与横裂及读数分别有正距。去掉这处场时缺少反向的支撑比较，尚不能由 (5) 排除 (1)。
