# 由隐标记选取追加报告

**原格推导，待复核。** 延续[分层估计](expansion.md)。事件现在可以读取追加输出，亦可读取真实角或尚未用作报告的随机数。还允许由标记在许多备选方案中选择一份。估计的是先按每份指定方案求预测、后用标记加权的量。

## 同时预置

固定 $p>1,\ t>1$，记 $q=(1+p)/2,\ u=p/q$。弱底表 $D$ 由强底表 $D_*$ 经独立高斯降级得来。如[邻域增长](expansion.md#原格上的条件矩)，以 $R$ 为格宽，取 $L$ 固定充分大。给出 $M$ 份备选追加表，对第 $i$ 份，

* 在至多 $N$ 个预定格上取强报告 $U_i$，各格的归一精度费用记为 $\eta_{iz}$。按[条件密度矩](rent.md#几何与精度)取固定几何和算子上盖。追加表在给定真场后与底表使用互相独立的噪声，各方案之间可以共用噪声。
* 用标准高斯降级 $U_i\to S_i$，要求给定 $D_*,U_i$ 后两份降级按各自独立核抽取。各降级系数均充分小，只依赖 $p,t$。
* 给一枚标签 $g_i=g_i(D_*,U_i)$，假定对于同一非负 $h=h(D_*)$ 有 $E[|g_i|^q\mid D_*]\le h$。例如先定任意共同标签 $G$，令 $g_i=E[G\mid D_*,U_i]$，可取 $h=E[|G|^q\mid D_*]$，于是 $\|h\|_u^{1/q}\le\|G\|_p$。

在同一概率空间给 $0\le H_i\le1$，$\sum_i H_i=H\le1$。这些量不要求对任何报告可测。设对底表有
$$
          E[H |E[k\mid D]|^u]\le\epsilon^u E|k|^u
               \quad\text{对任意 } k=k(D_*).                       \tag{1}
$$
对 $m\ge m_*(u)$ 有
$$
 \boxed{\quad
  \left(\sum_{i=1}^M E\left[H_i |E[g_i\mid D,S_i]|^p\right]\right)^{1/p}
    \le M^{1/(pt)}\epsilon^{(1-1/t)/q}\|h\|_u^{1/q}
          \exp\left\{\frac{C_{p,t}}{m}
             \left[N+\max_i\sum_z\Phi(m^2\eta_{iz})\right]\right\}.
           \quad}                                                   \tag{2}
$$
这里 $\Phi(s)=s+s^{1/(1-\gamma)}$ 如[条件密度矩 (1)](rent.md#几何与精度)。常数可依赖各项统一的固定几何上盖。

## 证明

置 $f=E[h\mid D]$，$J_i=E[H_i\mid D]$。由给定强报告后的降级核，
$E[|g_i|^q\mid D]\le f$。给定 $D$ 时由 Hölder 得
$$
 \begin{aligned}
 E\big[H_i|E[g_i\mid D,S_i]|^p\mid D\big]
   &\le J_i^{1-1/t}
          E[|E[g_i\mid D,S_i]|^{pt}\mid D]^{1/t}\\
   &\le J_i^{1-1/t}\, f^u W_i^{1/t}.
 \end{aligned}                                                     \tag{3}
$$
第二步在[追加降级的条件估计](supplement.md#证明)中保持输入 $q$，输出改为 $pt$，即令 $w=(1+q)/2$，$\nu_i$ 为强追加表的纯噪声，$b_i$ 为给定 $D$ 后 $U_i$ 相对 $\nu_i$ 的密度，取
$$
 W_i=
     \left(\int b_i^{w(q-1)/(q-w)}\,d\nu_i\right)^{pt(1/w-1/q)}
     \left(\int b_i^{2-2pt}\,d\nu_i\right)^{1/2}.
$$
只要追加降级对纯噪声满足 $L^w\to L^{2pt}$ 的超收缩即可。

对每个 $i$ 分别按本方案所用格号重排底表的分层。给定相应的第一层及以外弱报告 $R_1$ 后，其观测支撑在相应扩大盒之外。按[分层估计 (5) 的证明](expansion.md#追加表与事件)，
$$
        E[W_i^m\mid R_1]\le
                    \exp\left(C_{p,t}\sum_z\Phi(m^2\eta_{iz})\right).
$$
对 $W_i$ 用该文 (2)、(4) 得
$$
             E[f^u W_i]\le
            \exp\left\{\frac{C_{p,t}}m
                  \left[N+\sum_z\Phi(m^2\eta_{iz})\right]\right\}
                                   E h^u .
$$
对 (3) 取期望，再对 $i$ 求和，使用一次合并的 Hölder 得右端至多为
$$
       (E[H f^u])^{1-1/t}\left(\sum_i E[f^u W_i]\right)^{1/t}.
$$
由 (1) 即证。

## 选择的费用

若 $\epsilon\le e^{-a N},\ M\le e^{bN}$，$a>0$、$b<\infty$ 固定，先固定 $t$ 充分大使
$$
            b/(pt)<a(1-1/t)/(2q) .
$$
取全部 $\eta_{iz}\le\eta$，再取 $\eta>0$ 充分小。在 (2) 中选 $m=\eta^{-1/2}$，则左端至多为 $e^{-c N}\|h\|_u^{1/q}$，$c>0$。例如一路由 $N$ 个邻格组成时，有限度图中的各候选路线可以分别给出不同的追加表，再由全部隐数据选一路，底表只须对合并后的 $H$ 满足 (1)。

若只给一份方案，(2) 在 $t=2$ 即允许[分层估计 (5)](expansion.md#追加表与事件)中的标记读取 $S$ 与真角。不能据此将 (1) 换成单纯的 $E H$ 上盖。若把所选编号也交给预测者并据此重算条件律，所得预测一般与 (2) 左侧不同；(2) 也不将每条路径之外的全部追加报告免费并入 $S_i$。
